from contextlib import contextmanager
import os
from typing import Generator


from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker,Session

from app.core.config.env_config import EnvConfig
from app.core.data.source.local.base import Base


class Database:
    """Database connection and session management.
    Attributes:
        engine: SQLAlchemy engine instance.
        session: SQLAlchemy sessionmaker instance.
        Base: Declarative base for model definitions.
    Methods:
        get_Session: Generator that yields a database session.
    """
    def __init__(self,config: EnvConfig):
        """Initializes the Database with the given configuration.
        Args:
            config (EnvConfig): The environment configuration containing database connection details.
        """
        url=URL.create(
            drivername="postgresql+psycopg2",
            username=config.DB_USER,
            password=config.DB_PASSWORD,
            host=config.DB_HOST,
            port=config.DB_PORT,
            database=config.DB_NAME,
          )
        # Create the SQLAlchemy engine
        self.engine=create_engine(url, echo=True)

        # Create the sessionmaker
        self.session=sessionmaker(bind=self.engine,autocommit=False, autoflush=False)
        # Set the declarative base
        self.Base = Base
    def get_Session(self)->Generator[Session, None, None]:
        """Yields a database session.
        Yields:
            Generator[Session, None, None]: A generator that yields a SQLAlchemy Session instance.
        """
        session=self.session()
        try:
            yield session
        finally:
            session.close()



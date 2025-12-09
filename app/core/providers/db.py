from typing import Generator
from app.core.data.source.local.database import Database
from app.core.providers.env_config import get_env_config
from sqlalchemy.orm import Session


def get_db_session()->Generator[Session,None,None]:
    session=Database(get_env_config()).get_Session()
    yield from session
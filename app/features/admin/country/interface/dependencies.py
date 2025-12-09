from typing import Annotated
from app.core.providers.db import get_db_session
from app.features.admin.country.application.country_service import CountryService
from app.features.admin.country.application.interface.i_country_repository import ICountryRepository
from app.features.admin.country.infrastructure.repository.country_repository import CountryRepository
from fastapi import Depends
from sqlalchemy.orm import Session

def get_country_repository(db_session:Annotated[Session,Depends(get_db_session)])->ICountryRepository:
    return CountryRepository(session=db_session)
def get_country_service(country_repository:Annotated[ICountryRepository,Depends(get_country_repository)])->CountryService:
    return CountryService(country_repo=country_repository)
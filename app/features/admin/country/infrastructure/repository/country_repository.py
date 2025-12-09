import math
from fastapi import HTTPException
from sqlalchemy import func
from app.core.exceptions.repository import ConnectionFailure, RepositoryException, TransactionFailure, UniqueConstraintFailure
from app.features.admin.country.application.interface.i_country_repository import ICountryRepository
from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.infrastructure.mapper.map_country_entity_to_country_model import map_country_entity_to_country_model
from app.features.admin.country.infrastructure.mapper.map_county_model_to_contry_entity import county_model_to_country_entity
from app.features.admin.country.infrastructure.model.country_model import CountryModel
from sqlalchemy.orm import Session
from typing import override
from sqlalchemy.exc import OperationalError, SQLAlchemyError, IntegrityError


class CountryRepository(ICountryRepository):
    def __init__(self,session:Session):
        self.session:Session=session



    @override
    def get_all_countries(self, skip: int, limit: int) -> tuple[list[CountryEntity], int, int]:
        """
        Returns: (countries, total_count, total_pages)
        """
        try:

            countries = (
                self.session.query(CountryModel)
                .offset(skip)
                .limit(limit)
                .all()
            )

            # Count total records
            total = self.session.query(func.count(CountryModel.id)).scalar() or 0

            # Calculate total pages safely
            total_pages = math.ceil(total / limit) if limit and limit > 0 else 1

            # Map models to entities
            result = [county_model_to_country_entity(country) for country in countries]

            return result, total, total_pages
        except OperationalError as e:
            raise ConnectionFailure()
        except SQLAlchemyError as e:
            raise TransactionFailure()
        except Exception as e:
            raise RepositoryException()

    @override
    def get_country_by_id(self, country_id: int) -> CountryEntity:
        try:
            country = self.session.query(CountryModel)\
                .filter(CountryModel.id == country_id)\
                .first()
            if country is None:
                return None


            return county_model_to_country_entity(country)

        except OperationalError:
            raise ConnectionFailure()
        except SQLAlchemyError:
            raise TransactionFailure()
        except Exception:
            raise RepositoryException()

    @override
    def create_country(self,country_entity:CountryEntity)->CountryEntity:
        """
        """
        try:

            country_model=map_country_entity_to_country_model(country_entity)
            self.session.add(country_model)
            self.session.commit()
            return county_model_to_country_entity(country_model)
        except IntegrityError as e:
            self.session.rollback()
            raise UniqueConstraintFailure()
        except OperationalError as e:
            self.session.rollback()
            raise ConnectionFailure()
        except SQLAlchemyError as e:
            self.session.rollback()
            raise TransactionFailure()
        except Exception as e:
            self.session.rollback()
            raise RepositoryException()
      
    @override
    def update_country(self,country_id:int,country_entity:CountryEntity)->CountryEntity:
        """
        """
        try:

            country_model=self.session.query(CountryModel).filter(CountryModel.id==country_id).first()

            country_model=map_country_entity_to_country_model(country_entity,country_model)
            
            self.session.commit()
            return county_model_to_country_entity(country_model)
        except IntegrityError as e:
            self.session.rollback()
            raise UniqueConstraintFailure()
        except OperationalError as e:
            self.session.rollback()
            raise ConnectionFailure()
        except SQLAlchemyError as e:
            self.session.rollback()
            raise TransactionFailure()
        except Exception as e:
            self.session.rollback()
            raise RepositoryException()
    
    @override
    def delete_country(self,country_id:int):
        try:
            country=self.session.query(CountryModel).filter(CountryModel.id==country_id).first()
            self.session.delete(country)
            return True
        except OperationalError as e:
            self.session.rollback()
            raise ConnectionFailure()
        
        except SQLAlchemyError as e:
            self.session.rollback()
            raise TransactionFailure()
        except Exception as e:
            self.session.rollback()
            raise RepositoryException()

       

    





    

        

    
from app.features.admin.country.application.interface.i_country_repository import ICountryRepository
from app.features.admin.country.domain.entity.country_entity import CountryEntity


class CountryService:
    def __init__(self,country_repo:ICountryRepository):
        
        self.repository=country_repo
        
    def get_all_countries(self,skip:int,limit:int)->tuple[list[CountryEntity],int,int]:
        return self.repository.get_all_countries( skip, limit)
        
    def get_country_by_id(self,country_id:int):
        return self.repository.get_country_by_id(country_id)
        
    def create_country(self,country_entity:CountryEntity):
        return self.repository.create_country(country_entity)
    
    def update_country(self,country_id:int,country_entity:CountryEntity):
        return self.repository.update_country(country_id,country_entity)
    
    def delete_country(self,country_id:int):
        self.repository.delete_country(country_id)
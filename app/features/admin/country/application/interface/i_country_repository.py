from abc import ABC,abstractmethod

from app.features.admin.country.domain.entity.country_entity import CountryEntity


class ICountryRepository(ABC):
    """
    
    """
    @abstractmethod
    def get_all_countries(self,skip:int,limit:int)->tuple[list[CountryEntity],int,int]:
        """
        """
        pass
    @abstractmethod
    def get_country_by_id(self,country_id:int)->CountryEntity:
        """
        """
        pass
    @abstractmethod
    def create_country(self,country_entity:CountryEntity)->CountryEntity:
        """
        """
        pass
    @abstractmethod
    def update_country(self,country_id:int,country_entity:CountryEntity)->CountryEntity:
        """
        """
        pass
    @abstractmethod
    def delete_country(self,country_id:int)->bool:
        pass

        
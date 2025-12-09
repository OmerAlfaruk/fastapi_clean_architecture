from typing import Optional
from app.features.admin.country.domain.entity.country_entity import CountryEntity


from pydantic import BaseModel

class CreateCountryRequest(BaseModel):
    name:str
    country_code:str
    currency_code:str

class PaginationMeta(BaseModel):
    page:int
    total_pages:int
    page_size:int
    current_page:int
class PaginationMeta(BaseModel):
    current_page: int
    page_size: int
    total_pages: int
    total: int

class UpdateCountryRequest(BaseModel):
    name:Optional[str]=None
    country_code:Optional[str]=None
    currency_code:Optional[str]=None 
class CountryListResponse(BaseModel):
    status:str
    data:list[CountryEntity]
    meta:PaginationMeta



from typing import Optional

class CountryResponse(BaseModel):
    status: str
    data: Optional[CountryEntity] = None

from typing import Annotated
from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.interface.mapper.map_create_country_schema_to_entity import map_country_request_to_country_entity
from app.features.admin.country.interface.mapper.map_update_country_scchema_to_entity import map_update_country_schema_to_entity
from app.features.admin.country.interface.schema import CountryListResponse, CountryResponse, CreateCountryRequest, PaginationMeta, UpdateCountryRequest
from fastapi import APIRouter,Depends, Query,status
from app.core.router.router import get_versioned_router
from app.features.admin.country.application.country_service import CountryService
from app.features.admin.country.interface.dependencies import get_country_service


v1_router=get_versioned_router("1")

@v1_router.get("/countries")
def get_all_countries(
skip:Annotated[int,Query(ge=1,description="Page number should be greater than 0")],
    limit:Annotated[int,Query(ge=1,description="Page size should be greater than 0")],
    country_service:Annotated[CountryService,Depends(get_country_service)]
)->CountryListResponse:
    data,total,total_pages=country_service.get_all_countries(skip-1,limit)
    # create pagination meta
    meta = PaginationMeta(
    page=skip,
    current_page=skip,
    page_size=limit,
    total_pages=total_pages,
    total=total    # ✅ MISSING FIELD
)


    return CountryListResponse(status='success',data=data,meta=meta)

@v1_router.get("/countries/{country_id}")
def get_country_by_id(
    country_id:int,
    country_service:Annotated[CountryService,Depends(get_country_service)]
)->CountryResponse:
    data=country_service.get_country_by_id(country_id)
  
   
    
    return CountryResponse(status='success',data=data)

@v1_router.post("/countries")
def create_country(
    data:CreateCountryRequest,
    country_service:Annotated[CountryService,Depends(get_country_service)]
)->CountryResponse:
    country_entity=map_country_request_to_country_entity(data)
    
    data=country_service.create_country(country_entity)
    return CountryResponse(status='success',data=data)
@v1_router.patch("/countries/{country_id}")
def update_country(
    country_id:int,
    data:UpdateCountryRequest,
    country_service:Annotated[CountryService,Depends(get_country_service)]
)->CountryResponse:
    country_entity=map_update_country_schema_to_entity(data)
    
    updated_data=country_service.update_country(country_id,country_entity)
    return CountryResponse(status='success',data=updated_data)

@v1_router.delete("/countries/{country_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_country(
    country_id:int,
    country_service:Annotated[CountryService,Depends(get_country_service)]
):
    country_service.delete_country(country_id)
   



    

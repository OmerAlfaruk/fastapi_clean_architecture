from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.interface.schema import CreateCountryRequest


def map_country_request_to_country_entity(country_request:CreateCountryRequest)->CountryEntity:
    return CountryEntity(name=country_request.name,country_code=country_request.country_code,currency_code=country_request.currency_code)
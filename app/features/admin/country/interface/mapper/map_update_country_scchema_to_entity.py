from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.interface.schema import UpdateCountryRequest


def map_update_country_schema_to_entity(update_country_request:UpdateCountryRequest)->CountryEntity:
    return CountryEntity(name=update_country_request.name,country_code=update_country_request.country_code,currency_code=update_country_request.currency_code)
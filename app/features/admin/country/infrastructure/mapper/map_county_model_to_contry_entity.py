



from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.infrastructure.model.country_model import CountryModel


def county_model_to_country_entity(county_model:CountryModel)->CountryEntity:
    """Maps a CountryModel to a CountryEntity instance.
    Args:
        county_model (CountryModel): The CountryModel instance to be mapped.
    Returns:
        CountryEntity: The mapped CountryEntity instance.
    """
    if county_model is None:
        return None
    return CountryEntity(
        id=county_model.id,
        name=county_model.name,
        country_code=county_model.country_code,
        currency_code=county_model.currency_code,
        created_at=county_model.created_at,
        updated_at=county_model.updated_at
    )
    
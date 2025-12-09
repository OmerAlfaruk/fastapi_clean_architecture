# app/features/admin/country/infrastructure/mapper/map_country_entity_to_country_model.py

from typing import Optional
from sqlalchemy import inspect  # ← THIS IS THE CORRECT ONE
from app.features.admin.country.domain.entity.country_entity import CountryEntity
from app.features.admin.country.infrastructure.model.country_model import CountryModel


def map_country_entity_to_country_model(
    country_entity: CountryEntity,
    country_model: Optional[CountryModel] = None
) -> CountryModel:
    """
    Maps a CountryEntity (Pydantic/domain) to a CountryModel (SQLAlchemy ORM).
    If country_model is provided → partial update (PATCH)
    If not → create new instance
    """
    if country_model is None:
        return CountryModel(
            id=country_entity.id,
            name=country_entity.name,
            country_code=country_entity.country_code,
            currency_code=country_entity.currency_code,
            created_at=country_entity.created_at,
            updated_at=country_entity.updated_at,
        )

    # Proper SQLAlchemy inspector
    mapper = inspect(CountryModel)

    # Get all column attributes
    column_keys = {col.key for col in mapper.attrs if col.key in CountryModel.__table__.columns.keys()}

    # Define columns to skip during update (never update PK or audit fields)
    skip_columns = {col.key for col in mapper.primary_key} | {"created_at", "updated_at"}

    # Only update columns that exist and are not skipped
    for key in column_keys - skip_columns:
        if hasattr(country_entity, key):
            value = getattr(country_entity, key)
            if value is not None:  # Only set if value is provided (important for PATCH)
                setattr(country_model, key, value)

    return country_model
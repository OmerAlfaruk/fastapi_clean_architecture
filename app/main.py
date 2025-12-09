
from fastapi import FastAPI

from app.core.http_errors import register_error_handlers
from app.features.admin.country import v1_admin_country_router

app = FastAPI()

app.include_router(v1_admin_country_router,tags=["v1 Admin Country"])
register_error_handlers(app)



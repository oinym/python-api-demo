from src.database import engine, Base
from src.api.endpoints import router

# This is the "lazy" way to create tables on startup
Base.metadata.create_all(bind=engine)

app.include_router(router)
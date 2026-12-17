from fastapi import FastAPI

from .core.database import Base, engine

from .routers.customer import router as client_router
from .routers.products import router as product_router

app = FastAPI(
    title="Floreria Smart API", 
    version="1.0.1"
)

app.include_router(client_router)
app.include_router(product_router)



@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(
        bind=engine
    )

from fastapi import FastAPI
from . import model, database
from .routes import user_router
import uvicorn


model.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Ecommerce-site" , version="1.0")

app.include_router(user_router.router, prefix='/users' , tags=["Users"])


@app.get("/")
def normal():
    return "ended"


# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
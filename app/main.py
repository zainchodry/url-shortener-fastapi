from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users,auth,urls,analytics

app = FastAPI()


Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(auth.router)
app.include_router(urls.router)
app.include_router(analytics.router)



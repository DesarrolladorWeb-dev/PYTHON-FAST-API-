from fastapi import FastAPI
from routers import products , users , jwt_auth_users, basic_auth_user, usersdb
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Routers
# con esto tenemos todas las rutas de product
app.include_router(products.router)
app.include_router(users.router)
app.include_router(jwt_auth_users.router)
app.include_router(basic_auth_user.router)
app.include_router(usersdb.router)
# para usar archivos staticos - imagenes archivos etc 
# directory - es el nombre de la carpeta, /static es la url
app.mount("/static", StaticFiles(directory="static"),name="statico")

# uvicorn main:app --reload
# http://127.0.0.1:8000/redoc
# http://127.0.0.1:8000/docs

@app.get("/")
async def root():
    return "Hola FastApi "

@app.get("/url")
async def url():
    # json
    return {"url": "https://google.com/python"}
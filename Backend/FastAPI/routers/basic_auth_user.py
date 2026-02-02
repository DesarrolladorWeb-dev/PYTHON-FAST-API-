from fastapi import APIRouter, Depends, HTTPException,status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm



router = APIRouter()

# se encargara de gestionar la auth - al entrar en /login
oauth2 =  OAuth2PasswordBearer(tokenUrl="login") 


class User(BaseModel): #hereda un comportamiento de BaseModel
    username: str
    full_name: str
    email : str
    disabled:bool

class UserDB(User): 
    password: str


users_db = {
    # NOTA MIRAR LOS STRING QUE ESTEN CORRECTAMENTE ESCRITOS
    "usuario1":{
            "username": "usuario1",
            "full_name": "Brais Mou",
            "email" : "correouser1@gmail.com",
            "disabled":False,
            "password": "1234"
    },
    "user2":{
            "username": "user2",
            "full_name": "Brais Mou2",
            "email" : "correouser2@gmail.com",
            "disabled":True,
            "password": "654321"
    }

}

# AMBOS HACEN LO MISMO - y devuelven mismas respuestas pero uno consulta a UserDB y el otro a User
def search_user_db(username: str):
    if username in users_db:
        #le pasamos multiples parametros usando **
        #? creamos el usuario usando la Heredacion - y se crea en base al users_db[username]
        return UserDB(**users_db[username])
    

def search_user(username: str):
    if username in users_db:
        #? creamos el usuario usando BaseModel -  y se crea en base al users_db[username]
        return User(**users_db[username])


# dependemos de oauth2 tenga contenido que es la api que se guardo al ingresar con user y pass

async def current_user(token: str = Depends(oauth2)):
    user = search_user(token) 
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de autenticación inválidas",
            headers={"WWW-Authenticate": "Bearer"})

    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Usuario inactivo")

    return user
# AUTENTICACION
# sera de tipo OAuth2PasswordRequestForm  #caputamos usuario y contraseña
# Depence() : la dependencia de todo el sistema de autenticacion
# la dependencia significa que cuando yo quiero informacion de mi usuario - depende de que este autenticado y asi realizar toda peticion de nuestra api
# y esta linea dice :  el form OAuth2PasswordRequestForm significa que va a recibir datos pero no depende de nadie
@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="El usuario no es correcto")

    user = search_user_db(form.username)
    if not form.password == user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="La contraseña no es correcta")

    return {"access_token": user.username, "token_type": "bearer"}

# dependera de que este usuario este autenticado
@router.get("/users/me") 
async def me(user:User = Depends(current_user)):
    return user
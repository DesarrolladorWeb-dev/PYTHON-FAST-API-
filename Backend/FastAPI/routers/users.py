from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter()


# Entidad user
# el BaseModel nos da la capacidad de crear una entidad , y tratar con la entidad
class User(BaseModel): #hereda un comportamiento de BaseModel
    id: int
    name: str
    surname : str
    url: str
    age:int
    
# aqui creara automaticamente el json por el uso de BaseModel - crea el json
users_list = [  
    User( id=1, name = "Brais", surname = "Moure", url = "http://moure.dev", age= 35),
    User( id=2 ,name = "Moure",surname =  "dev",url= "http://moure.dev", age= 20),
    User( id=3, name = "Juan", surname = "lujan", url= "http://moure.dev", age= 40)]


@router.get("/usersjson")
async def usersjson():
    return [{"name":"Brais","surname":"moure","url" : "https://moure.dev", "age":35},
            {"name":"Moure","surname":"dev","url" : "https://mouredev.dev","age":20},
            {"name":"Juan","surname":"lujan","url" : "https://juan.dev","age":40}
        ]


@router.get('/users')
async def users():
    return users_list

# Path
@router.get('/user/{id}')
async def user(id:int): #le pasamos el tipo de dato 
    return search_user(id)

# Query -?id=2&name=brains
@router.get('/user/')
async def user(id:int, name:str): #le pasamos el tipo de dato 
    return search_user(id)

# Post
@router.post("/user/",response_model=User, status_code=201)
async def user(user: User): #el usuario que le pasaremos sera de tipo usuario
    if  type(search_user(user.id)) == User:
        raise HTTPException(status_code=404,detail="El usuario ya existe")
    
    users_list.append(user)
    return "{'success': 'Usuario Creado'}"

@router.put("/user/")
async def user(user: User):
    found = False

    for index,saved_user in enumerate(users_list):
        if saved_user.id == user.id:
            users_list[index] = user #al encontrarlo en la lista, actualizamos
            found = True

    if not found:
        return "{'error': 'No se ha actualizado el usuario'}"
    else:
        return user
    
# Eliminar
@router.delete('/user/{id}')
async def user(id:int):
    found = False

    # Buscaremos el id parametro
    for index,saved_user in enumerate(users_list):
        if saved_user.id == id: #le pasamos directamente el id
            del users_list[index] #del - eliminar usando lista
            found = True

    if not found:
        return "{'error': 'No se ha eliminado el usuario'}"
    else:
        return "{'success': 'Usuario eliminado '}"


def search_user(id: int):
        # filter devuelve un objeto
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0] #creamos nuestra lista y accedemos al primer elemento de la lista
    except:
        return "{'error': 'No se a encontrado el usuario'}" #si ocurre un error


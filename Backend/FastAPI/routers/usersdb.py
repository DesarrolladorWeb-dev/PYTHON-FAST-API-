# Users db Api#

from fastapi import APIRouter, HTTPException,status
# que es la que se encuentra en la carpeta db
from db.models.user import User
from db.schemas.user import user_schema , users_schema
from db.client import db_client
# podremos crear un ObjectId
from bson import ObjectId


router = APIRouter(prefix='/userdb', #para que todo corra por este pat
                    tags=["userdb"], #agrupa en la documentacion en products
                    responses={status.HTTP_404_NOT_FOUND : {"message":"No encontrado" }}) #caso de error



    
# aqui creara automaticamente el json por el uso de BaseModel - crea el json


# una lista de usuarios es lo que nos devolvera - para la documentacion
@router.get('/', response_model=list[User])
async def users():
    # es capaz de retornar todos los usuario
    return users_schema(db_client.local.users.find())

# Path
@router.get('/{id}')
async def user(id:str): #le pasamos el tipo de dato 
    return search_user("_id", ObjectId(id)) #creamos el objectid

# Query -?id=2&name=brains
@router.get('/')
async def user(id:str): #le pasamos el tipo de dato 
    return search_user("_id",  ObjectId(id))


# Post
@router.post("/",response_model=User, status_code=status.HTTP_201_CREATED )
async def user(user: User): #el usuario que le pasaremos sera de tipo usuario
    if  type(search_user("email", user.email)) == User:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="El usuario ya existe")

    # # por eso usamos pydamic  el user sera automaticamente un json
    user_dict = dict(user) #transfomamos el usuario en un diccionario
    # # Eliminamos el id de nuestro usuario 
    del user_dict["id"]

    # # cuando insertamos ya podriamos usar el id
    id = db_client.local.users.insert_one(user_dict).inserted_id
    # # le enviamos el objeto encontrado con ese id (actuakmente creado)
    # #  a user_schema para que lo pase a json y ayudara a retornar un objeto tipo usuario
    new_user = user_schema(db_client.local.users.find_one({"_id" : id}))

    # # le pasa todo los campos de new_user y creamos un usuario de tipo User
    return User(**new_user)



@router.put("/", response_model=User)
async def user(user: User):
    user_dict = dict(user)
    del user_dict["id"]

    try:    
        # actualizar todo el objeto y quiero que lo remplace a user_dict 
        db_client.local.users.find_one_and_replace({"_id" : ObjectId(user.id)}, user_dict)
    except:
        return "{'error': 'No se ha actualizado el usuario'}"

    return search_user("_id" , ObjectId(user.id))
    
# Eliminar
# si se elimina correctamente mostramos 204 no devuelvo nada
@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT) 
async def user(id:str ):
    found = db_client.local.users.find_one_and_delete({"_id" : ObjectId(id)})

    if not found:
        return "{'error': 'No se ha eliminado el usuario'}"
    else:
        return "{'success': 'Usuario eliminado '}"


def search_user(field: str , key):
        # filter devuelve un objeto
    
    try:
        # criterio de busqueda y la clave de busqueda 
        user = db_client.local.users.find_one({field: key})
        return User(**user_schema(user))
    except:
        return "{'error': 'No se a encontrado el usuario'}" #si ocurre un error


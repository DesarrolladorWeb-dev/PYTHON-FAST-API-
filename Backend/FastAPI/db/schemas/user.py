# entre el modelo y el uso de la base de datos
def user_schema(user) -> dict:
    # crear un json que coincida con nuestro objeto de modelo
    return {"id" : str(user["_id"]),
            "username" : user["username"],
            "email" : user["email"],}

def users_schema(users) -> list:
    # crea un json con cada uno de ellos 
    return [user_schema(user) for user in users]
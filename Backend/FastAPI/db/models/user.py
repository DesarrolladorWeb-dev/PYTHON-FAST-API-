# pydantic es para que lo transforme en json aut

# class User(BaseModel): #hereda un comportamiento de BaseModel
#     id: str | None  #ke  decimos que  es opcional el id  es decir que pude que el campo id no nos llegue
#     username: str 
#     email : str


from pydantic import BaseModel
from typing import Optional 


class User(BaseModel):
    # de esta manera funciona el opcional
    id: Optional[str] = None
    username: str
    email: str
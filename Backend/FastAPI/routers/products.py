from fastapi import APIRouter

# el prefijo es que por defecto todos tendran products en su url 
router = APIRouter(prefix='/products', #para que todo corra por este pat
                    tags=["products"], #agrupa en la documentacion en products
                    responses={404 : {"message":"No encontrado" }}) #caso de error

products_list =["Producto1", "products2", "products3", "products4", "products5"]


@router.get('/')
async def products():
    return products_list

@router.get('/{id}')
async def products(id:int):
    return products_list[id]
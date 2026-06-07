from fastapi import APIRouter, Body, Depends
from typing import Annotated
from dependencies import verify_api_token

router=APIRouter(
    prefix="/products"
)

productos_agregados: list[dict]= [] #Lista creada para ver los productos que se guarden 

@router.post ("/")
async def agregar(
    nombre: Annotated [str, Body()],# uso de annotated para validar datos y especificar que los datos se envian desde el cuerpo
    precio: Annotated [int, Body()]):

    producto_nuevo=[nombre,precio]

    productos_agregados.append(producto_nuevo) #Agregamos el producto nuevo a la lista
    
    return{"mensaje":"Se guardo el producto de manera correcta",
           "producto": producto_nuevo}


@router.get("/")
async def lista_de_productos():
    return productos_agregados
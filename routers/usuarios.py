from fastapi import APIRouter, Body, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Annotated


router= APIRouter(
    prefix="/users",
)


class Users(BaseModel): #Modelo para validar los datos que entran 
    username: Annotated[str, Field(min_length=5)] #nombre 5 letras o más
    edad: Annotated[int, Field (ge=18)]  #edad 18 o más

db_usuarios: list[dict]= [] # dicc vacío 

@router.post ("/")
async def crear_usuario(usuarioregistrado:Annotated[Users, (Body)]):
    for i in db_usuarios: #for para recorrer la lista 
        if i ["username"]== usuarioregistrado.username: # revisa si el usuario ya está registrado
            raise HTTPException(status_code=400, detail="Este usuario ya se encuentra en la lista")
        
    nuevo={"id":len(db_usuarios)+1,
           "username":usuarioregistrado.username,
           "edad":usuarioregistrado.edad}
# si no se encuentra un usuario que se intenta registrar, se agrega a la lista y se asigna id

    db_usuarios.append(nuevo)
    return{"mensaje":f"Bienvenido/a {usuarioregistrado.username}",
           "cliente": nuevo}

@router.get ("/{user_id}")
async def buscar_usuario(
    user_id: Annotated [int,Path(gt=0)],
    categoria:Annotated[str, Query(min_length=3)] ="general"):

    for i in db_usuarios: #función para buscar por id
        if i ["id"] == user_id:
            return {"información": i,
               "categoria":categoria}
    
    raise HTTPException(status_code=404, detail="No se encontro el usuario en la lista")






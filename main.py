from fastapi import FastAPI, Depends
from routers import productos
from routers import usuarios
from dependencies import verify_api_token

app= FastAPI(title="Mi primer Api")


@app.get ("/",tags=["Root"])
def root():
    return{"mensaje": "Bienvenidos a mi Api funcionando"}# Mensaje de Bienvenida en la url y swagger

#Routers y uso de dependencia 
app.include_router(productos.router,dependencies=[Depends(verify_api_token)])
app.include_router(usuarios.router)

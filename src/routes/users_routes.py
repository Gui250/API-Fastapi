from fastapi import APIRouter
from fastapi.responses import JSONResponse

users_routes = APIRouter(tags=["Usuários"])

@users_routes.post("/users")
async def criar_usuario():

    return JSONResponse(
        status_code=201,
        content={
            "message": "Usuário criado com sucesso"
        }
    )
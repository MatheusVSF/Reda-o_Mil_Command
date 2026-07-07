from fastapi import FastAPI
from pydantic import BaseModel
from commands.corrigir_command import CorrigirRedacaoCommand
from services.ia_service import IAService
from rag.chain import criar_chain

app = FastAPI()

rag_chain = criar_chain()
ia_service = IAService(rag_chain)

class RedacaoPayload(BaseModel):
    texto: str

@app.post("/corrigir")
def corrigir(payload: RedacaoPayload):
    texto = payload.texto

    command = CorrigirRedacaoCommand(ia_service, texto)

    resultado = command.execute()

    return resultado


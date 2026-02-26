from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AssinaturaCreate(BaseModel):
    co_seq_cidadao: Optional[int] = None
    cpf_paciente: str
    nome_paciente: Optional[str] = None
    data_nascimento: Optional[str] = None
    nome_mae: Optional[str] = None
    cpf_responsavel: Optional[str] = None
    nome_responsavel: Optional[str] = None
    assinatura_base64: str
    biometria_utilizada: bool = False


class AssinaturaResponse(BaseModel):
    id: int
    co_seq_cidadao: Optional[int]
    cpf_paciente: str
    hash_assinatura: str
    biometria_utilizada: bool
    data_hora: datetime

    model_config = {
        "from_attributes": True
    }

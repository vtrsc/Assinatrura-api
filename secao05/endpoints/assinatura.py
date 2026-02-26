from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.deps import get_db
from schemas import AssinaturaCreate, AssinaturaResponse
import crud

router = APIRouter(prefix="/assinaturas", tags=["Assinaturas"])


@router.get("/{cpf}", response_model=AssinaturaResponse)
def buscar_assinatura_por_cpf(cpf: str, db: Session = Depends(get_db)):
    
    assinatura = crud.buscar_por_cpf(db, cpf)

    if not assinatura:
        raise HTTPException(status_code=404, detail="Assinatura não encontrada")

    return assinatura


@router.post("/", response_model=AssinaturaResponse)
def criar_assinatura(assinatura: AssinaturaCreate, db: Session = Depends(get_db)):
    return crud.criar_assinatura(db, assinatura)

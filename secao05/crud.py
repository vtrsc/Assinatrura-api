from sqlalchemy.orm import Session
from models import Assinatura

import hashlib
import datetime
from schemas import AssinaturaCreate


def buscar_por_cpf(db: Session, cpf: str):
    return db.query(Assinatura)\
        .filter(Assinatura.cpf_paciente == cpf)\
        .first()


def criar_assinatura(db: Session, assinatura: AssinaturaCreate):

    # Geração de hash mais segura
    hash_input = f"{assinatura.cpf_paciente}{assinatura.nome_paciente}{assinatura.assinatura_base64}"
    hash_assinatura = hashlib.sha256(hash_input.encode()).hexdigest()

    nova_assinatura = Assinatura(
        co_seq_cidadao=assinatura.co_seq_cidadao,
        cpf_paciente=assinatura.cpf_paciente,
        nome_paciente=assinatura.nome_paciente,
        data_nascimento=assinatura.data_nascimento,
        nome_mae=assinatura.nome_mae,
        cpf_responsavel=assinatura.cpf_responsavel,
        nome_responsavel=assinatura.nome_responsavel,
        hash_assinatura=hash_assinatura,
        biometria_utilizada=assinatura.biometria_utilizada,
        data_hora=datetime.datetime.utcnow()
    )

    db.add(nova_assinatura)
    db.commit()
    db.refresh(nova_assinatura)
    return nova_assinatura

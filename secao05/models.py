from sqlalchemy import Column, Integer, String, Boolean, DateTime
from core.database  import Base



class Assinatura(Base):
    __tablename__ = "assinatura"

    id = Column(Integer, primary_key=True, index=True)
    co_seq_cidadao = Column(Integer)
    cpf_paciente = Column(String, index=True)
    nome_paciente = Column(String)
    data_nascimento = Column(String)
    nome_mae = Column(String)
    cpf_responsavel = Column(String)
    nome_responsavel = Column(String)

    hash_assinatura = Column(String, nullable=False)
    biometria_utilizada = Column(Boolean, default=False)
    data_hora = Column(DateTime)

from database import Base
from sqlalchemy import Column, Integer, String, Date, Float

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    data_nascimento = Column(Date, nullable=False)
    peso = Column(Float, nullable=False)
    altura = Column(Float, nullable=False)
    cpf = Column(String, nullable=False)
    telefone = Column(String, nullable=False)
    email = Column(String, nullable=False)
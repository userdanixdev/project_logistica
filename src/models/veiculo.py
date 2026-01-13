from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR, DECIMAL, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Veiculo(Base):
    __tablename__= "veiculo"
    id_veiculo = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(VARCHAR(10),unique=True, nullable=False)
    tipo= Column(VARCHAR(10),nullable=False)

    # Relacionamentos: A entidade 'veiculo' pode realizar varias 'entregas'.
    # Mas a entidade 'entregas' está somente relacionada a somente um 'veiculo'.

    entregas = relationship("Entrega", back_populates='veiculo')
    
from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Motorista(Base):
    __tablename__= "motorista"
    id_motorista = Column(Integer, primary_key=True, autoincrement=True)
    cnh = Column(Integer, nullable=False)
    nome = Column(VARCHAR(30), nullable=False)

    # Relacionamentos: A entidade 'motorista' se relaciona com diramente com a entidade associativa 'entrega'.
# Um 'motorista' pode realizar uma ou várias entregas. As 'entregas' estão associadas a somente um motorista.

    entregas = relationship("Entrega", back_populates='motorista')

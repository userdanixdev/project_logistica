from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Cliente(Base):
    __tablename__ = 'cliente'
    id_cliente = Column(Integer, primary_key = True)
    nome = Column(VARCHAR, nullable=False)
    cpf = Column(VARCHAR(14), unique= True, nullable=False)
    
    # Relacionamentos: A entidade 'cliente' se relaciona diretamente com a entidade 'endereco' e 'pedido'

    enderecos = relationship("Endereco", back_populates = "cliente", cascade= "all, delete-orphan")
    # Se o cliente for removido, os endereços também.
    pedidos = relationship("Pedido", back_populates= "cliente")

    # Apagou cliente → endereços somem
    # Removeu endereço da lista → banco apaga
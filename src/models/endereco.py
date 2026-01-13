from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Endereco(Base):
    __tablename__ = "endereco"
    id_endereco = Column(Integer, primary_key=True, autoincrement=True)
    id_cliente = Column(Integer, ForeignKey("cliente.id_cliente",ondelete="CASCADE"), nullable=False)
    logradouro = Column(VARCHAR(20), nullable=False)
    numero = Column(VARCHAR(5), nullable=False)
    cidade = Column(VARCHAR(10), nullable=False)
    estado = Column(VARCHAR(3), nullable=False)

    # Relacionamento: Entidade 'endereco' tem relação direta com a entidade 'cliente':
    # Um cliente pode ter mais de um endereço para entrega

    cliente = relationship("Cliente",back_populates = "enderecos")
    # Evite duplicar o mesmo endereço:
    __table_args__ = (
    UniqueConstraint(
        "id_cliente", "logradouro", "numero",
        name="uq_cliente_endereco"),)
    
    # 'ondelete="CASCADE" -> Quando um cliente é apagado e não faz mais sentido manter os endereços.
    # Então, o cliente é apagado e todos os ''endereços'' ligados somem automaticamente.
    

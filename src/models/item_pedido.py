from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class ItemPedido(Base):
    __tablename__="item_pedido"
    id_item_pedido = Column(Integer, primary_key=True, autoincrement=True)
    quantidade = Column(Integer, nullable=False)
    id_produto = Column(Integer, ForeignKey("produto.id_produto",ondelete="RESTRICT"),nullable=False)
    id_pedido = Column(Integer, ForeignKey("pedido.id_pedido",ondelete="CASCADE"),nullable=False)

    # Relacionamento: A entidade associativa 'item_pedido' se associa as entidades: 'produto' e 'pedido'
    # Um pedido possui diversos itens, cada item pertence a um único pedido.
    # Um produto tem em vários 'item_pedido' e um 'item_pedido' referencia um único pedido.

    produto = relationship("Produto", back_populates="itens")
    pedido = relationship("Pedido", back_populates="itens")
    # Não usei chave composta:
    __table_args__ = (
    UniqueConstraint(
        "id_pedido", "id_produto",name="uq_pedido_produto"),)
    
    # 'ondelete = restrict' -> PROÍBE a exclusão do registro pai se existir algum filho relacionado.
        # É o comportamento mais seguro para dados históricos.
            # Isso protege o histórico de vendas.

    # 'ondelete="CASCADE" -> Quando um pedido é cancelado e não faz mais sentido manter itens sem pedido
    # Então, o pedido é apagado e todos os 'item_pedido' ligados somem automaticamente.
    

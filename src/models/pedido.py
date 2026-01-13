from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Pedido(Base):
    __tablename__= "pedido"
    id_pedido = Column(Integer, primary_key=True, autoincrement=True)
    id_cliente = Column(Integer, ForeignKey("cliente.id_cliente",ondelete="RESTRICT"), nullable=False)
    data_pedido = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    # Relacionamento:  A entidade 'pedido' tem relacionamento direto com 'cliente'.
                        # Um cliente pode fazer vários pedidos.
                        # Um pedido pertence a apenas um cliente.
    # Relacionamento : A entidade 'pedido' tem relacionamento direto a entidade 'entrega'.
                        # Um pedido pode conter várias entregas 
                        # Cada entrega pertence a um pedido.
    # Relacionamento : A entidade 'pedido' tem relacionamento direto 'item_pedido'.
                        # Um pedido pode possuir vários itens.
                        # Cada item pertence a um único pedido.

    cliente = relationship("Cliente", back_populates='pedidos')
    # Entrega sem pedido não faz sentido:
    entregas = relationship("Entrega", back_populates='pedido', cascade="all, delete-orphan")
    itens = relationship("ItemPedido", back_populates='pedido', cascade="all, delete-orphan")

    # ondelete="RESTRICT" O cliente não pode ser apagado ser o 'pedido' existir.
    # Pedido apagado → entregas somem
    # Motorista e veículo NÃO são apagados                            




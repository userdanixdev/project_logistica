from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Entrega(Base):
    __tablename__= "entrega"
    id_entrega = Column(Integer, primary_key=True, autoincrement=True)
    id_pedido = Column(Integer, ForeignKey("pedido.id_pedido",ondelete="CASCADE"), nullable=False)
    id_motorista = Column(Integer, ForeignKey("motorista.id_motorista",ondelete="RESTRICT"), nullable=False)
    id_veiculo = Column(Integer, ForeignKey("veiculo.id_veiculo", ondelete="RESTRICT"), nullable = False)
    data_entrega = Column(DateTime, default=lambda: datetime.now(timezone.utc),nullable=False)

    # Relacionamentos:
    # A entidade associativa 'entrega' se relaciona diretamente com 'pedido'.
    # Um pedido pode ter várias entregas assim como cada entrega pertence a um único pedido.

# A entidade associativa 'entrega' se relaciona diretamente com 'veiculo' e 'motorista'
# Um 'motorista' pode realizar varias entregas , a entidade 'entregas' possui somente um motorista,
# Um veiculo pdoe realizar varias entregas mas a entidade 'entrega' está associada somente a um 'veiculo'.

    veiculo = relationship("Veiculo", back_populates='entregas')
    motorista = relationship("Motorista", back_populates='entregas')
    pedido = relationship("Pedido", back_populates='entregas')

    # Pedido apagado → entregas somem
    # Motorista e veículo NÃO são apagados                            




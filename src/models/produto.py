from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR, DECIMAL
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Produto(Base):
    __tablename__= "produto"
    id_produto = Column(Integer, primary_key=True, autoincrement=True)
    preco_unitario = Column(DECIMAL, nullable=False)
    nome = Column(VARCHAR(20), nullable=False)
    id_categoria = Column(Integer, ForeignKey("categoria.id_categoria",ondelete="RESTRICT"), nullable=False)

    # Relacionamentos: A entidade 'produto' pode possuir somente um único 'item_pedido'
                        # Vários 'itens_pedido' pertencem a um único 'produto'
    # Relacionamentos: A entidade 'produto' possui uma 'categoria'                        
                        # A entidade 'categoria' possui diversos 'produtos'
    itens = relationship("ItemPedido", back_populates="produto")
    categoria = relationship("Categoria", back_populates="produtos")

    # Produto não pode ser apagado se foi vendido
    # Histórico preservado
    

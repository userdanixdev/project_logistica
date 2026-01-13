from sqlalchemy import Column, Integer, ForeignKey, DateTime, VARCHAR, DECIMAL, String
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from src.database.base import Base

class Categoria(Base):
    __tablename__= "categoria"
    id_categoria = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String)

    # Relaciomentos: A entidade 'categoria' se relaciona diretamente com a entidade 'produto'.
    # Um 'produto' pode possuir diversas categorias mas a 'categoria' pertence a somente um 'produto'.

    produtos = relationship("Produto", back_populates = "categoria")
    

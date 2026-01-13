
from src.database.connection import engine
# Importa o engine do SQLAlchemy, que representa a conexão com o banco (SQLite, DuckDB, etc).
# É ele que sabe onde está o banco (sqlite:///biblioteca.db, por exemplo).
# Sem isso o SQLAlchemy não tem como executar comandos SQL.
from src.database.base import Base
# A Base contém 'Base.metadata' e contêm todas as tabelas registradas na pasta 'models'
# Todos os 'models' DEVEM herdar dessa mesma Base.

# importa todos os models:
from src.models.categoria import Categoria
from src.models.cliente import Cliente
from src.models.endereco import Endereco
from src.models.entrega import Entrega
from src.models.item_pedido import ItemPedido
from src.models.motorista import Motorista
from src.models.pedido import Pedido
from src.models.produto import Produto
from src.models.veiculo import Veiculo



def create_tables():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    create_tables()
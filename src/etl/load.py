# Carga de dados para popular o banco de dados:

from pathlib import Path
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy import text
from src.models.categoria import Categoria
from src.models.cliente import Cliente
from src.models.endereco import Endereco
from src.models.entrega import Entrega
from src.models.item_pedido import ItemPedido
from src.models.motorista import Motorista
from src.models.pedido import Pedido
from src.models.produto import Produto
from src.models.veiculo import Veiculo
from src.database.connection import engine, SessionLocal


# Funções utilitárias:


def obter_caminho_csv(nome_arquivo: str) -> str:
    """Retorna o caminho absoluto do CSV baseado na localização deste script."""
    caminho = Path(__file__).resolve().parent.parent.parent / "data" / "silver" / nome_arquivo
    return str(caminho)

def tabela_populada(engine, nome_tabela: str) -> bool:
    """Verifica se a tabela tem registros sem usar ORM."""
    with engine.connect() as conn:
        result = conn.execute(text(f"SELECT COUNT(*) FROM {nome_tabela}"))
        return result.scalar() > 0

def popular_tabela(session: Session, modelo, arquivo_csv: str, nome_tabela: str, mapeamento_cols: dict = None):
    """Popula a tabela usando bulk_insert_mappings e ignora relationships."""
    if tabela_populada(session.get_bind(), nome_tabela):
        print(f"[INFO] {nome_tabela} já está populada. Pulando...")
        return

    arquivo = Path(arquivo_csv)
    if not arquivo.exists():
        print(f"[WARNING] Arquivo CSV não encontrado: {arquivo_csv}. Pulando...")
        return

    df = pd.read_csv(arquivo)
    if mapeamento_cols:
        df = df.rename(columns=mapeamento_cols)

    # Filtra apenas colunas que existem no banco:
    colunas_validas = [c.name for c in modelo.__table__.columns]
    registros = [{k: v for k, v in row.items() if k in colunas_validas} for row in df.to_dict(orient="records")]

    # Ajustes de tipos
    for r in registros:
        # Datas
        if 'data_pedido' in r and pd.notna(r['data_pedido']):
            r['data_pedido'] = pd.to_datetime(r['data_pedido'])
        if 'data_entrega' in r and pd.notna(r['data_entrega']):
            r['data_entrega'] = pd.to_datetime(r['data_entrega'])
        # DECIMAL
        if 'preco_unitario' in r and pd.notna(r['preco_unitario']):
            r['preco_unitario'] = float(r['preco_unitario'])

    if registros:
        session.bulk_insert_mappings(modelo, registros)
        session.commit()
        print(f"[INFO] {nome_tabela} populada com {len(registros)} registros")
    else:
        print(f"[INFO] {nome_tabela}: nenhum registro válido para inserir")

# -------------------------------
# Execução do ETL
# -------------------------------

def main():
    session = SessionLocal()
    try:
        # Popula tabelas na ordem correta (respeitando FKs)
        popular_tabela(session, Categoria, obter_caminho_csv("categoria.csv"), "categoria")
        popular_tabela(session, Cliente, obter_caminho_csv("cliente.csv"), "cliente")
        popular_tabela(session, Endereco, obter_caminho_csv("endereco.csv"), "endereco")
        popular_tabela(session, Produto, obter_caminho_csv("produto.csv"), "produto")
        popular_tabela(session, Motorista, obter_caminho_csv("motorista.csv"), "motorista")
        popular_tabela(session, Veiculo, obter_caminho_csv("veiculo.csv"), "veiculo")
        popular_tabela(session, Pedido, obter_caminho_csv("pedido.csv"), "pedido")
        popular_tabela(session, ItemPedido, obter_caminho_csv("item_pedido.csv"), "item_pedido")
        popular_tabela(session, Entrega, obter_caminho_csv("entrega.csv"), "entrega")
    finally:
        session.close()
        print("[INFO] Sessão encerrada, banco populado com sucesso!")

if __name__ == "__main__":
    main()

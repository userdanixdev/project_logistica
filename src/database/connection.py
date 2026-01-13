from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///database_logistic.db"

engine = create_engine(DATABASE_URL, echo=True, future=True)

SessionLocal = sessionmaker(bind=engine)

# Conexão isolada e fácil troca de BD

# A classe 'base' usada para criar modelos ORM no SQLAlchemy 2.0+.
# Ela é o novo padrão oficial para definir tabelas como classes Python.
# Ele serve para Centralizar o mapeamento ORM, registrar automaticamente todas as tabelas
# permitir o uso de Base.metadata.create_all(), padronizar o projeto e evitar APIs antigas (declarative_base())


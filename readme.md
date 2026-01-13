# Projeto de Modelagem de Banco de Dados – Sistema de Logística

## Descrição Geral

Este projeto tem como objetivo demonstrar, de forma prática e estruturada, o processo completo de **modelagem de banco de dados relacional**, abrangendo desde o **modelo conceitual (MER)** até a **implementação do modelo físico**, utilizando **Python**, **SQLAlchemy** e **SQLite**.

O estudo foi desenvolvido a partir de um cenário logístico fictício, no qual uma empresa precisava normalizar uma planilha de entregas oriundas de ambientes transacionais. Sendo necessárias a normalização em entidades específicas como clientes, produtos, pedidos e entregas, envolvendo motoristas e veículos. A modelagem foi elaborada de modo a garantir **integridade referencial**, **normalização dos dados** e **preservação de informações históricas**.

---

## 🎯 Objetivos do Projeto

- Aplicar conceitos de **modelagem conceitual, lógica e física** de dados  
- Demonstrar o uso de **ORM (Object-Relational Mapping)** com SQLAlchemy  
- Implementar regras de **integridade referencial** e **restrições de unicidade**  
- Demonstrar práticas de ETL (Extract, Transform and Load)

---

## 🧠 Modelagem de Dados:

O desenvolvimento do projeto seguiu as seguintes etapas:

### Modelo Conceitual (MER):

O Modelo Entidade-Relacionamento foi elaborado com base na notação de **Peter Chen** identificando entidades, atributos e relacionamentos de acordo com os requisitos do domínio logístico.

> O diagrama conceitual encontra-se disponível em:

![img](src/docs/model_concept_peter_chen_der.png)

---

### Modelo Lógico:

O modelo lógico foi construído segundo a abordagem relacional proposta por **James Martin**, realizando a transformação das entidades em tabelas, definição de chaves primárias e estrangeiras e normalização dos dados.

> O diagrama lógico está disponível em:

![img](src/docs/model_logic_james_martin.png)

---

### Modelo Físico:

O modelo físico foi implementado utilizando **SQLAlchemy**, respeitando as decisões tomadas nas etapas anteriores e aplicando regras de integridade diretamente no banco de dados.

Foram utilizadas:

- Chaves primárias simples
- Chaves estrangeiras
- Restrições de unicidade (`UniqueConstraint`)
- Regras de exclusão (`ON DELETE CASCADE` e `ON DELETE RESTRICT`)
- Relacionamentos ORM com `cascade="all, delete-orphan"` quando aplicável

---

## 🧩 Tecnologias Utilizadas:

- **Python 3.11**
- **SQLAlchemy**
- **SQLite**
- **Jupyter Notebook**
- **Git / GitHub**
- **Pandas**
- **Dbdesigner**
- **Brmodeler**
- **DB Browser**

---

## 📂 Estrutura do Projeto

```
project_logistica/
│
├── .db_logistic_project (Ambiente Virtual)
├── data
│   ├── bronze                      # Dados formalizados tabulares históricos
│   ├── raw                         # Dados brutos 
│   ├── silver                      # Dados normalizados
├── notebooks/
│   ├── entidades_classes.ipynb
│   ├── ingestion_bronze.ipynb
│   ├── tranform_data_silver.ipynb
│   ├── gold_layer_analytics.ipynb
├── src/
│   ├── database/
│   │   ├── base.py
│   │   ├── connection.py
│   ├── docs/
│   │   ├── model_concept_peter_chen_der.png
│   │   ├── model_logic_james_martin.png
│   ├── etl/
│   |   ├── load.py
│   ├── models/
│   │   ├── categoria.py
│   │   ├── cliente.py
│   │   ├── endereco.py
│   │   ├── entrega.py
│   │   ├── item_pedido.py
│   │   ├── motorista.py
│   │   ├── pedido.py
│   │   ├── produto.py
│   │   └── veiculo.py
└── create_db.py
└── database_logistic.db
└── .gitignore
└── requirements.txt
└── readme.md

```

## 🔐 Integridade Referencial e Regras de Exclusão:

As regras de exclusão foram definidas com base na dependência entre as entidades:

- **CASCADE** foi aplicado quando a entidade dependente não possui significado sem sua entidade principal:

  - Pedido → ItemPedido  
  - Pedido → Entrega  
  - Cliente → Endereço  

- **RESTRICT** foi utilizado para proteger dados históricos e de cadastro base:

  - Produto → ItemPedido  
  - Cliente → Pedido  
  - Motorista → Entrega  
  - Veículo → Entrega  

Além disso, o ORM SQLAlchemy foi configurado com `cascade="all, delete-orphan"` nos relacionamentos apropriados, garantindo a remoção automática de registros órfãos no nível da aplicação.

---

## Criação do Banco de Dados:

Para criar o banco de dados e gerar as tabelas, execute:

```
python create_db.py
```

O banco de dados database_logistic.db será criado automaticamente na raiz do projeto.

## 📒 Notebooks:

O diretório notebooks contém arquivos Jupyter utilizados para:

- Testar a criação das tabelas
- Validar relacionamentos
- O notebook **transform_data_silver** faz parte do código produtivo, sendo utilizado para transformar os dados brutos em um formato adequado às regras de integridade e relacionamento para o banco de dados relacional.

## 🥇 Camada Gold:

A camada Gold representa o nível final de dados do projeto, contendo informações tratadas, consolidadas e prontas para consumo analítico.

Nesta camada, os dados já passaram por todas as etapas do processo de ETL, garantindo integridade referencial entre as tabelas, padronização de tipos e formatos.

Dados limpos, consistentes e relacionamentos resolvidos entre entidades do negócio. Os dados da camada Gold são utilizados diretamente para consultas SQL, análises exploratórias, relatórios e dashboards.

## 🎯 Objetivo da Camada Gold:

O principal objetivo da camada Gold é fornecer uma base confiável para responder perguntas de negócio, como:

- Quantos pedidos cada cliente realizou
- Faturamento total e por cliente
- Ticket médio por pedido
- Produtos mais vendidos


```
Todas essas informações são obtidas a partir de consultas SQL sobre dados já normalizados, sem necessidade de novos tratamentos.
```

## 📚 Considerações Finais:

Este projeto demonstra, de forma integrada, a aplicação prática dos conceitos de modelagem de dados, desde o levantamento conceitual até a implementação física em um banco relacional. A abordagem adotada prioriza a consistência dos dados, a preservação do histórico e a clareza estrutural, tornando o projeto adequado tanto para fins acadêmicos quanto para apresentação em portfólio técnico.

## 👤 Autor:

``` Daniel Martins França ```


## 📬 Contato:

- 📧 Email: [f.daniel.m@gmail.com](mailto:f.daniel.m@gmail.com)  
- 💼 LinkedIn: [www.linkedin.com/in/danixdev](https://www.linkedin.com/in/danixdev)  
- 📁 Trabalhos: [hwww.danixdev.blogspot.com/2026/01/normalizacao-de-dados-na-area-de.html](https://danixdev.blogspot.com/2026/01/normalizacao-de-dados-na-area-de.html)


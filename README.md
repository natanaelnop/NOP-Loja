# Sistema de Gerenciamento de Loja (Backend Core) ⚙️

Este projeto foca no **desenvolvimento do ecossistema backend** de um sistema de varejo. Construído em **Python**, ele gerencia toda a inteligência de negócio, desde a validação de fluxos de venda até a persistência robusta em um banco de dados **MySQL**.

> **Nota:** Este projeto é focado estritamente em **Lógica de Backend**. A interação é realizada via CLI (Interface de Linha de Comando), priorizando a estrutura de dados, modularização de código e segurança.

## 🚀 Arquitetura e Funcionalidades Backend

* **Persistência Relacional:** Modelagem e manipulação de dados em MySQL com consultas otimizadas.
* **Segurança de Credenciais:** Implementação de variáveis de ambiente (`.env`) para proteger dados sensíveis de conexão.
* **Motor de Vendas:** Lógica de processamento de pedidos com validação de estoque em tempo real e geração de logs de transação.
* **Gerenciador de Estoque:** Entrada, saída e consulta de mercadorias.
* **IO de Dados:** Módulo de exportação de relatórios em `.txt` com algoritmos para evitar sobrescrita de arquivos (usando timestamps).
* **Modularização:** Código dividido em módulos de responsabilidade única (`Single Responsibility Principle`).

## 🛠️ Stack Técnica

* **Linguagem:** Python 3.x
* **Banco de Dados:** MySQL
* **Bibliotecas Core:**
    * `mysql-connector-python`: Driver de comunicação BD-Aplicação.
    * `python-dotenv`: Gestão de variáveis de ambiente.
    * `random` & `datetime`: Geração de hashes de produtos e controle cronológico.

## 📋 Requisitos do Banco de Dados

Para rodar o core do backend, certifique-se de ter o MySQL ativo com a seguinte estrutura:

```sql
CREATE DATABASE loja;
USE loja;

CREATE TABLE loja (
    nome_produto VARCHAR(100) NOT NULL,
    valor_produto DECIMAL(10, 2) NOT NULL,
    estoque INT NOT NULL,
    codigo INT PRIMARY KEY
);
```

## 🔧 Configuração do Ambiente

1.  Instale as dependências de backend:
    ```bash
    pip install mysql-connector-python python-dotenv
    ```
2.  Configure sua chave de acesso no arquivo `.env`:
    ```env
    DB_PASSWORD=sua_senha_segura
    ```

## 📂 Organização de Módulos

* `main.py`: Inicialização do serviço e handshake com o banco.
* `menu.py`: Orquestrador de chamadas dos módulos.
* `cadastro.py`: Lógica de inserção e validação de duplicidade.
* `consulta.py`: Engine de busca e exportação de dados.
* `abastecimento.py`: Processamento de incremento de inventário.
* `venda.py`: Core logic de decremento de estoque e resumo de carrinho.

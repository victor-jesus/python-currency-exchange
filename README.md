# 💱 Currency Exchange CLI

Uma ferramenta de linha de comando (CLI) para conversão de moedas em tempo real, desenvolvida em **Python**.

Desafio feito para integração com a sintaxe da linguagem Python.

---

## 🎯 Objetivo do Projeto

O principal intuito deste projeto foi consolidar conhecimentos em:

- **Sintaxe do Python**
- **Consumo de APIs:** Requisições HTTP (GET) utilizando a biblioteca `requests`.
- **Serialização e Desserialização:** Transformação de dados JSON (da API) em Objetos Python estruturados e seguros.
- **Validação de Dados:** Uso do **Pydantic** para garantir a integridade dos tipos de dados recebidos.
- **Virtualização**

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+**
- **Requests** (Consumo da AwesomeAPI)
- **Pydantic** (Modelagem e validação de dados)

## 📂 Estrutura do Projeto

```text
currency-exchange/
├── models.py          # Definição da classe (Modelo) e validação Pydantic
├── app.py             # Lógica principal e interação com usuário (Controller/View)
├── requirements.txt   # Dependências do projeto
└── README.md          # Documentação
```

## 🚀 Como rodar o projeto

- Pré-requisitos
Certifique-se de ter o Python instalado em sua máquina.

- Passo a passo
1. Clone o repositório:

```Bash
git clone https://github.com/victor-jesus/python-currency-exchange.git
cd python-currency-exchange
```

```Bash
Crie e ative um ambiente virtual:
# No Linux/Mac:
python3 -m venv venv
source venv/bin/activate
```

```Bash
# No Windows:
python -m venv venv
.\venv\Scripts\activate
```

```Bash
Instale as dependências:
pip install -r requirements.txt
Execute a aplicação:
```

```Bash
python app.py
```

## ⚙️ Exemplo de Uso
Ao rodar o programa, você insere os códigos das moedas (ex: USD para Dólar, BRL para Real, EUR para Euro):

``` Plaintext
Moeda de origem (ex: USD): USD
Moeda de destino (ex: BRL): BRL

------------------------------
Conversão: Dólar Americano/Real Brasileiro
Cotação: 1 USD = 5.15 BRL
------------------------------
```

## 📚 Fonte de Dados
As cotações são obtidas em tempo real através da [AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas).

Desenvolvido por Victor Gustavo durante estudos de **Python**.

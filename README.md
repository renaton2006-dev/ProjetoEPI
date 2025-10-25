# case_techway

Para executar o site do nosso cliente você precisa ter o `python` instalado na sua maquina e seguir os passos a seguir.

## Como executar

1. **Instale o Django:** `pip install django`
2. **Execute o Serviço:** `python manage.py runserver`
3. **Acesse esse link:** Entre no link: http://172.0.0.1:8000

# JJ Investimentos - Sistema Web (Django)

Este projeto foi desenvolvido pela equipe OSD da empresa Softway como parte da manutenção e ampliação do sistema SaaS para o cliente **JJ Investimentos LTDA.**

## 🚀 Funcionalidades
- Página principal com imagens corrigidas.
- Tela de colaboradores com operações **CRUD** (Criar, Ler, Atualizar e Excluir).
- Persistência dos dados no banco de dados SQLite.

## 🧠 Tecnologias Utilizadas
- Python 3.x
- Django 5.x
- HTML / CSS / Bootstrap
- SQLite

## ⚙️ Como Executar o Projeto

```bash
# Criar o ambiente virtual
python -m venv venv
venv\Scripts\activate  # (Windows)

# Instalar dependências
pip install -r requirements.txt

# Aplicar migrações
python manage.py migrate

# Rodar o servidor
python manage.py runserver

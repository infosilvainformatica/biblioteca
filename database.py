from flask_sqlalchemy import SQLAlchemy

# ============================================================
# database.py - Instância do banco de dados
# ============================================================
# Criamos o objeto 'db' aqui e importamos em todos os
# arquivos que precisam interagir com o banco de dados.
# Isso evita importações circulares no Flask.
# ============================================================

db = SQLAlchemy()

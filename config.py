import os

# ============================================================
# config.py - Configurações centrais da aplicação
# ============================================================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Configuração principal da aplicação."""

    # Em produção (Railway/Render), defina a variável de ambiente SECRET_KEY
    # Em desenvolvimento local, usa o valor padrão abaixo
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'biblioteca-escolar-chave-dev-2024'

    # Banco de dados: usa variável DATABASE_URL se existir (produção),
    # caso contrário usa SQLite local
    DATABASE_URL = os.environ.get('DATABASE_URL')
    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    else:
        SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'biblioteca.db')

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'img')
    LIVROS_POR_PAGINA = 10
    DIAS_EMPRESTIMO = 14

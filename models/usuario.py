from database import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# ============================================================
# models/usuario.py - Modelo de Usuário
# ============================================================
# Um modelo representa uma tabela no banco de dados.
# Cada atributo da classe vira uma coluna na tabela.
# ============================================================


class Usuario(db.Model):
    """
    Modelo que representa um usuário do sistema.
    Pode ser aluno ou administrador.
    """

    # Nome da tabela no banco de dados
    __tablename__ = 'usuarios'

    # Colunas da tabela
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(200), nullable=False)
    tipo = db.Column(db.String(20), default='aluno')  # 'aluno' ou 'admin'
    ativo = db.Column(db.Boolean, default=True)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    foto = db.Column(db.String(200), default='default.png')

    # Relacionamento: um usuário pode ter vários empréstimos
    emprestimos = db.relationship('Emprestimo', backref='usuario', lazy=True)

    def set_senha(self, senha):
        """Converte a senha em hash antes de salvar."""
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha):
        """Verifica se a senha digitada confere com o hash salvo."""
        return check_password_hash(self.senha_hash, senha)

    def is_admin(self):
        """Retorna True se o usuário for administrador."""
        return self.tipo == 'admin'

    def __repr__(self):
        """Representação textual do objeto (útil para debug)."""
        return f'<Usuario {self.nome}>'

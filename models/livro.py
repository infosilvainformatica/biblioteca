from database import db
from datetime import datetime

# ============================================================
# models/livro.py - Modelo de Livro
# ============================================================


class Livro(db.Model):
    """Modelo que representa um livro no acervo da biblioteca."""

    __tablename__ = 'livros'

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    autor = db.Column(db.String(150), nullable=False)
    editora = db.Column(db.String(150))
    ano = db.Column(db.Integer)
    isbn = db.Column(db.String(20), unique=True)
    categoria = db.Column(db.String(80), nullable=False)
    quantidade_total = db.Column(db.Integer, default=1)
    quantidade_disponivel = db.Column(db.Integer, default=1)
    descricao = db.Column(db.Text)
    capa = db.Column(db.String(200), default='livro_default.png')
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    # Relacionamento: um livro pode ter vários empréstimos
    emprestimos = db.relationship('Emprestimo', backref='livro', lazy=True)

    def esta_disponivel(self):
        """Verifica se há exemplares disponíveis."""
        return self.quantidade_disponivel > 0

    def __repr__(self):
        return f'<Livro {self.titulo}>'

from database import db
from datetime import datetime, date

# ============================================================
# models/emprestimo.py - Modelo de Empréstimo
# ============================================================


class Emprestimo(db.Model):
    """Modelo que representa um empréstimo de livro."""

    __tablename__ = 'emprestimos'

    id = db.Column(db.Integer, primary_key=True)

    # Chaves estrangeiras: ligam o empréstimo ao usuário e ao livro
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    livro_id = db.Column(db.Integer, db.ForeignKey('livros.id'), nullable=False)

    data_emprestimo = db.Column(db.Date, default=date.today)
    data_prevista = db.Column(db.Date, nullable=False)
    data_devolucao = db.Column(db.Date, nullable=True)  # None = ainda emprestado

    status = db.Column(db.String(20), default='ativo')  # 'ativo', 'devolvido', 'atrasado'
    observacao = db.Column(db.Text)

    def esta_atrasado(self):
        """Verifica se o empréstimo está atrasado."""
        if self.status == 'devolvido':
            return False
        return date.today() > self.data_prevista

    def dias_atraso(self):
        """Calcula quantos dias de atraso."""
        if not self.esta_atrasado():
            return 0
        return (date.today() - self.data_prevista).days

    def dias_restantes(self):
        """Calcula quantos dias restam para devolução."""
        if self.status == 'devolvido':
            return 0
        delta = self.data_prevista - date.today()
        return delta.days

    def __repr__(self):
        return f'<Emprestimo livro={self.livro_id} usuario={self.usuario_id}>'

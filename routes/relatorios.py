from flask import Blueprint, render_template
from database import db
from models import Livro, Emprestimo, Usuario
from utils import admin_obrigatorio
from sqlalchemy import func
from datetime import date

# ============================================================
# routes/relatorios.py - Relatórios e estatísticas
# ============================================================

relatorios_bp = Blueprint('relatorios', __name__, url_prefix='/relatorios')


@relatorios_bp.route('/')
@admin_obrigatorio
def index():
    """Painel de relatórios."""

    # Livros mais emprestados
    top_livros = db.session.query(
        Livro.titulo,
        Livro.autor,
        func.count(Emprestimo.id).label('total')
    ).join(Emprestimo).group_by(Livro.id).order_by(
        func.count(Emprestimo.id).desc()
    ).limit(10).all()

    # Usuários mais ativos
    top_usuarios = db.session.query(
        Usuario.nome,
        Usuario.email,
        func.count(Emprestimo.id).label('total')
    ).join(Emprestimo).group_by(Usuario.id).order_by(
        func.count(Emprestimo.id).desc()
    ).limit(10).all()

    # Empréstimos atrasados
    atrasados = Emprestimo.query.filter(
        Emprestimo.status.in_(['ativo', 'atrasado']),
        Emprestimo.data_prevista < date.today()
    ).all()

    # Empréstimos por categoria
    por_categoria = db.session.query(
        Livro.categoria,
        func.count(Emprestimo.id).label('total')
    ).join(Emprestimo).group_by(Livro.categoria).order_by(
        func.count(Emprestimo.id).desc()
    ).all()

    # Total geral
    total_emprestimos = Emprestimo.query.count()
    total_devolvidos = Emprestimo.query.filter_by(status='devolvido').count()
    total_ativos = Emprestimo.query.filter(
        Emprestimo.status.in_(['ativo', 'atrasado'])
    ).count()

    return render_template('reports/index.html',
        top_livros=top_livros,
        top_usuarios=top_usuarios,
        atrasados=atrasados,
        por_categoria=por_categoria,
        total_emprestimos=total_emprestimos,
        total_devolvidos=total_devolvidos,
        total_ativos=total_ativos
    )

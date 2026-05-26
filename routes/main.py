from flask import Blueprint, render_template, session, redirect, url_for
from database import db
from models import Usuario, Livro, Emprestimo
from utils import login_obrigatorio
from datetime import date

# ============================================================
# routes/main.py - Rotas principais (dashboard, home)
# ============================================================

main = Blueprint('main', __name__)


@main.route('/')
def index():
    """Página inicial: redireciona conforme estado de login."""
    if 'usuario_id' in session:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))


@main.route('/dashboard')
@login_obrigatorio
def dashboard():
    """Dashboard principal com estatísticas resumidas."""

    # Estatísticas gerais
    total_livros = Livro.query.count()
    total_usuarios = Usuario.query.filter_by(ativo=True).count()
    emprestimos_ativos = Emprestimo.query.filter_by(status='ativo').count()

    # Empréstimos atrasados
    emprestimos_atrasados = Emprestimo.query.filter(
        Emprestimo.status == 'ativo',
        Emprestimo.data_prevista < date.today()
    ).count()

    # Livros mais emprestados (top 5)
    from sqlalchemy import func
    top_livros = db.session.query(
        Livro.titulo, func.count(Emprestimo.id).label('total')
    ).join(Emprestimo).group_by(Livro.id).order_by(func.count(Emprestimo.id).desc()).limit(5).all()

    # Últimos empréstimos
    ultimos_emprestimos = Emprestimo.query.order_by(
        Emprestimo.data_emprestimo.desc()
    ).limit(5).all()

    return render_template('main/dashboard.html',
        total_livros=total_livros,
        total_usuarios=total_usuarios,
        emprestimos_ativos=emprestimos_ativos,
        emprestimos_atrasados=emprestimos_atrasados,
        top_livros=top_livros,
        ultimos_emprestimos=ultimos_emprestimos
    )

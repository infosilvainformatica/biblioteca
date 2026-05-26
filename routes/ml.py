from flask import Blueprint, render_template, request, session
from models import Emprestimo, Livro, Usuario
from services import (
    verificar_ml, estatisticas_gerais, prever_risco_atraso,
    recomendar_livros, ranking_por_categoria, ML_DISPONIVEL
)
from utils import login_obrigatorio, admin_obrigatorio

# ============================================================
# routes/ml.py — Rotas da Sprint 7: Machine Learning
# ============================================================

ml_bp = Blueprint('ml', __name__, url_prefix='/ml')


@ml_bp.route('/')
@admin_obrigatorio
def painel():
    """
    Painel principal de Machine Learning.
    Mostra estatísticas gerais e análises com Pandas.
    """
    todos_emprestimos = Emprestimo.query.all()
    todos_livros      = Livro.query.all()

    # Chama o serviço de ML para calcular as estatísticas
    stats = estatisticas_gerais(todos_emprestimos, todos_livros)

    # Ranking de popularidade por categoria
    ranking = ranking_por_categoria(todos_emprestimos)

    return render_template('ml/painel.html',
        ml_disponivel=ML_DISPONIVEL,
        stats=stats,
        ranking=ranking
    )


@ml_bp.route('/risco-usuario/<int:usuario_id>')
@admin_obrigatorio
def risco_usuario(usuario_id):
    """
    Mostra o risco de atraso de um usuário específico.
    Demonstra previsão baseada em histórico.
    """
    usuario = Usuario.query.get_or_404(usuario_id)
    historico = Emprestimo.query.filter_by(usuario_id=usuario_id).all()

    risco = prever_risco_atraso(historico)

    return render_template('ml/risco_usuario.html',
        usuario=usuario,
        historico=historico,
        risco=risco,
        ml_disponivel=ML_DISPONIVEL
    )


@ml_bp.route('/risco-todos')
@admin_obrigatorio
def risco_todos():
    """
    Lista todos os alunos com seus níveis de risco de atraso.
    """
    alunos = Usuario.query.filter_by(tipo='aluno', ativo=True).all()

    alunos_risco = []
    for aluno in alunos:
        historico = Emprestimo.query.filter_by(usuario_id=aluno.id).all()
        risco = prever_risco_atraso(historico)
        alunos_risco.append({
            'usuario': aluno,
            'risco': risco,
            'total_emprestimos': len(historico)
        })

    # Ordena por score de risco (maior primeiro)
    alunos_risco.sort(key=lambda x: x['risco']['score'], reverse=True)

    return render_template('ml/risco_todos.html',
        alunos_risco=alunos_risco,
        ml_disponivel=ML_DISPONIVEL
    )


@ml_bp.route('/recomendacoes/<int:livro_id>')
@login_obrigatorio
def recomendacoes(livro_id):
    """
    Recomenda livros similares usando KNN.
    Acessível por alunos e admins.
    """
    livro_atual  = Livro.query.get_or_404(livro_id)
    todos_livros = Livro.query.all()

    sugestoes = recomendar_livros(livro_atual, todos_livros)

    return render_template('ml/recomendacoes.html',
        livro=livro_atual,
        sugestoes=sugestoes,
        ml_disponivel=ML_DISPONIVEL
    )

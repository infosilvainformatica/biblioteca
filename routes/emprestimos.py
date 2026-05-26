from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import db
from models import Emprestimo, Livro, Usuario
from utils import login_obrigatorio, admin_obrigatorio, calcular_data_prevista
from datetime import date

# ============================================================
# routes/emprestimos.py - Controle de empréstimos
# ============================================================

emprestimos_bp = Blueprint('emprestimos', __name__, url_prefix='/emprestimos')


@emprestimos_bp.route('/')
@login_obrigatorio
def listar():
    """Lista empréstimos: admin vê todos, aluno vê os seus."""
    if session.get('tipo') == 'admin':
        emprestimos = Emprestimo.query.order_by(
            Emprestimo.data_emprestimo.desc()
        ).all()
    else:
        emprestimos = Emprestimo.query.filter_by(
            usuario_id=session['usuario_id']
        ).order_by(Emprestimo.data_emprestimo.desc()).all()

    # Atualiza status de atrasados automaticamente
    for emp in emprestimos:
        if emp.status == 'ativo' and emp.esta_atrasado():
            emp.status = 'atrasado'
    db.session.commit()

    return render_template('loans/listar.html', emprestimos=emprestimos)


@emprestimos_bp.route('/novo', methods=['GET', 'POST'])
@admin_obrigatorio
def novo():
    """Realiza um novo empréstimo (somente admin)."""
    if request.method == 'POST':
        usuario_id = request.form.get('usuario_id')
        livro_id = request.form.get('livro_id')

        livro = Livro.query.get(livro_id)
        usuario = Usuario.query.get(usuario_id)

        if not livro or not usuario:
            flash('Usuário ou livro inválido.', 'erro')
            return redirect(url_for('emprestimos.novo'))

        if not livro.esta_disponivel():
            flash('Este livro não tem exemplares disponíveis.', 'erro')
            return redirect(url_for('emprestimos.novo'))

        # Verifica se o usuário já tem esse livro emprestado
        ja_emprestado = Emprestimo.query.filter_by(
            usuario_id=usuario_id,
            livro_id=livro_id,
            status='ativo'
        ).first()

        if ja_emprestado:
            flash('Este usuário já está com este livro.', 'erro')
            return redirect(url_for('emprestimos.novo'))

        # Cria o empréstimo
        emprestimo = Emprestimo(
            usuario_id=usuario_id,
            livro_id=livro_id,
            data_prevista=calcular_data_prevista(14)
        )

        # Diminui a quantidade disponível
        livro.quantidade_disponivel -= 1

        db.session.add(emprestimo)
        db.session.commit()

        flash(f'Empréstimo realizado! Devolução prevista para {emprestimo.data_prevista.strftime("%d/%m/%Y")}.', 'sucesso')
        return redirect(url_for('emprestimos.listar'))

    # Dados para o formulário
    usuarios = Usuario.query.filter_by(ativo=True, tipo='aluno').all()
    livros = Livro.query.filter(Livro.quantidade_disponivel > 0).order_by(Livro.titulo).all()

    return render_template('loans/novo.html', usuarios=usuarios, livros=livros)


@emprestimos_bp.route('/<int:id>/devolver', methods=['POST'])
@admin_obrigatorio
def devolver(id):
    """Registra a devolução de um livro."""
    emprestimo = Emprestimo.query.get_or_404(id)

    if emprestimo.status == 'devolvido':
        flash('Este livro já foi devolvido.', 'aviso')
        return redirect(url_for('emprestimos.listar'))

    emprestimo.status = 'devolvido'
    emprestimo.data_devolucao = date.today()
    emprestimo.livro.quantidade_disponivel += 1

    db.session.commit()
    flash('Devolução registrada com sucesso!', 'sucesso')
    return redirect(url_for('emprestimos.listar'))


@emprestimos_bp.route('/meus')
@login_obrigatorio
def meus():
    """Histórico de empréstimos do aluno logado."""
    emprestimos = Emprestimo.query.filter_by(
        usuario_id=session['usuario_id']
    ).order_by(Emprestimo.data_emprestimo.desc()).all()

    return render_template('loans/meus.html', emprestimos=emprestimos)

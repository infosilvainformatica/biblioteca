from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from database import db
from models import Livro
from utils import login_obrigatorio, admin_obrigatorio, categorias_disponiveis

# ============================================================
# routes/livros.py - CRUD completo de Livros
# ============================================================

livros_bp = Blueprint('livros', __name__, url_prefix='/livros')


@livros_bp.route('/')
@login_obrigatorio
def listar():
    """Lista todos os livros com busca e filtro por categoria."""
    busca = request.args.get('busca', '')
    categoria = request.args.get('categoria', '')

    query = Livro.query

    if busca:
        query = query.filter(
            (Livro.titulo.ilike(f'%{busca}%')) |
            (Livro.autor.ilike(f'%{busca}%')) |
            (Livro.isbn.ilike(f'%{busca}%'))
        )

    if categoria:
        query = query.filter_by(categoria=categoria)

    livros = query.order_by(Livro.titulo).all()
    categorias = categorias_disponiveis()

    return render_template('books/listar.html',
        livros=livros,
        categorias=categorias,
        busca=busca,
        categoria_selecionada=categoria
    )


@livros_bp.route('/novo', methods=['GET', 'POST'])
@admin_obrigatorio
def novo():
    """Cadastro de novo livro (somente admin)."""
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        autor = request.form.get('autor', '').strip()
        categoria = request.form.get('categoria', '').strip()

        if not titulo or not autor or not categoria:
            flash('Título, autor e categoria são obrigatórios.', 'erro')
            return render_template('books/form.html', categorias=categorias_disponiveis(), livro=None)

        quantidade = int(request.form.get('quantidade_total', 1))

        livro = Livro(
            titulo=titulo,
            autor=autor,
            editora=request.form.get('editora', ''),
            ano=request.form.get('ano') or None,
            isbn=request.form.get('isbn', '') or None,
            categoria=categoria,
            quantidade_total=quantidade,
            quantidade_disponivel=quantidade,
            descricao=request.form.get('descricao', '')
        )

        db.session.add(livro)
        db.session.commit()
        flash(f'Livro "{livro.titulo}" cadastrado com sucesso!', 'sucesso')
        return redirect(url_for('livros.listar'))

    return render_template('books/form.html', categorias=categorias_disponiveis(), livro=None)


@livros_bp.route('/<int:id>')
@login_obrigatorio
def detalhe(id):
    """Exibe detalhes de um livro específico."""
    livro = Livro.query.get_or_404(id)
    return render_template('books/detalhe.html', livro=livro)


@livros_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@admin_obrigatorio
def editar(id):
    """Edição de livro existente (somente admin)."""
    livro = Livro.query.get_or_404(id)

    if request.method == 'POST':
        livro.titulo = request.form.get('titulo', '').strip()
        livro.autor = request.form.get('autor', '').strip()
        livro.editora = request.form.get('editora', '')
        livro.ano = request.form.get('ano') or None
        livro.isbn = request.form.get('isbn', '') or None
        livro.categoria = request.form.get('categoria', '')
        livro.descricao = request.form.get('descricao', '')

        nova_quantidade = int(request.form.get('quantidade_total', 1))
        diferenca = nova_quantidade - livro.quantidade_total
        livro.quantidade_total = nova_quantidade
        livro.quantidade_disponivel = max(0, livro.quantidade_disponivel + diferenca)

        db.session.commit()
        flash(f'Livro "{livro.titulo}" atualizado com sucesso!', 'sucesso')
        return redirect(url_for('livros.detalhe', id=livro.id))

    return render_template('books/form.html', categorias=categorias_disponiveis(), livro=livro)


@livros_bp.route('/<int:id>/excluir', methods=['POST'])
@admin_obrigatorio
def excluir(id):
    """Exclusão de livro (somente admin)."""
    livro = Livro.query.get_or_404(id)

    if livro.emprestimos:
        flash('Não é possível excluir um livro com histórico de empréstimos.', 'erro')
        return redirect(url_for('livros.detalhe', id=id))

    db.session.delete(livro)
    db.session.commit()
    flash('Livro excluído com sucesso.', 'sucesso')
    return redirect(url_for('livros.listar'))


# ============================================================
# API JSON — endpoint para busca via JavaScript (Fetch API)
# ============================================================

@livros_bp.route('/api/buscar')
@login_obrigatorio
def api_buscar():
    """Retorna lista de livros em formato JSON para o front-end."""
    busca = request.args.get('q', '')
    livros = Livro.query.filter(
        Livro.titulo.ilike(f'%{busca}%')
    ).limit(10).all()

    resultado = [{
        'id': l.id,
        'titulo': l.titulo,
        'autor': l.autor,
        'disponivel': l.esta_disponivel(),
        'quantidade_disponivel': l.quantidade_disponivel
    } for l in livros]

    return jsonify(resultado)

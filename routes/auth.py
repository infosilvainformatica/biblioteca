from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import db
from models import Usuario

# ============================================================
# routes/auth.py - Rotas de autenticação
# ============================================================
# Blueprint é uma forma de organizar rotas em grupos.
# Aqui ficam: login, logout, registro, editar perfil.
# ============================================================

auth = Blueprint('auth', __name__)


@auth.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login."""
    # Se já estiver logado, vai direto ao dashboard
    if 'usuario_id' in session:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '')

        # Busca o usuário pelo e-mail
        usuario = Usuario.query.filter_by(email=email, ativo=True).first()

        if usuario and usuario.verificar_senha(senha):
            # Salva dados na sessão (memória do servidor)
            session['usuario_id'] = usuario.id
            session['nome'] = usuario.nome
            session['tipo'] = usuario.tipo
            flash(f'Bem-vindo(a), {usuario.nome}!', 'sucesso')
            return redirect(url_for('main.dashboard'))
        else:
            flash('E-mail ou senha inválidos.', 'erro')

    return render_template('auth/login.html')


@auth.route('/logout')
def logout():
    """Encerra a sessão do usuário."""
    session.clear()
    flash('Você saiu do sistema.', 'info')
    return redirect(url_for('auth.login'))


@auth.route('/registro', methods=['GET', 'POST'])
def registro():
    """Cadastro de novo usuário."""
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip()
        senha = request.form.get('senha', '')
        confirmar = request.form.get('confirmar', '')

        # Validações básicas
        if not nome or not email or not senha:
            flash('Preencha todos os campos obrigatórios.', 'erro')
            return render_template('auth/registro.html')

        if senha != confirmar:
            flash('As senhas não coincidem.', 'erro')
            return render_template('auth/registro.html')

        if len(senha) < 6:
            flash('A senha deve ter pelo menos 6 caracteres.', 'erro')
            return render_template('auth/registro.html')

        # Verifica se e-mail já existe
        if Usuario.query.filter_by(email=email).first():
            flash('Este e-mail já está cadastrado.', 'erro')
            return render_template('auth/registro.html')

        # Cria o novo usuário
        novo_usuario = Usuario(nome=nome, email=email, tipo='aluno')
        novo_usuario.set_senha(senha)

        db.session.add(novo_usuario)
        db.session.commit()

        flash('Cadastro realizado com sucesso! Faça login.', 'sucesso')
        return redirect(url_for('auth.login'))

    return render_template('auth/registro.html')


@auth.route('/perfil', methods=['GET', 'POST'])
def perfil():
    """Edição de perfil do usuário logado."""
    if 'usuario_id' not in session:
        return redirect(url_for('auth.login'))

    usuario = Usuario.query.get(session['usuario_id'])

    if request.method == 'POST':
        usuario.nome = request.form.get('nome', '').strip()
        nova_senha = request.form.get('nova_senha', '')

        if nova_senha:
            if len(nova_senha) < 6:
                flash('A nova senha deve ter pelo menos 6 caracteres.', 'erro')
                return render_template('auth/perfil.html', usuario=usuario)
            usuario.set_senha(nova_senha)

        db.session.commit()
        session['nome'] = usuario.nome
        flash('Perfil atualizado com sucesso!', 'sucesso')
        return redirect(url_for('auth.perfil'))

    return render_template('auth/perfil.html', usuario=usuario)

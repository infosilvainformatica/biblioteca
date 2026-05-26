from functools import wraps
from flask import session, redirect, url_for, flash

# ============================================================
# utils/decorators.py - Decoradores de proteção de rotas
# ============================================================
# Decoradores são funções que "envolvem" outras funções.
# Aqui usamos para proteger páginas que exigem login.
# ============================================================


def login_obrigatorio(f):
    """
    Decorador que exige que o usuário esteja logado.
    Se não estiver, redireciona para a página de login.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_id' not in session:
            flash('Você precisa estar logado para acessar esta página.', 'aviso')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_obrigatorio(f):
    """
    Decorador que exige que o usuário seja administrador.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_id' not in session:
            flash('Você precisa estar logado.', 'aviso')
            return redirect(url_for('auth.login'))
        if session.get('tipo') != 'admin':
            flash('Acesso restrito a administradores.', 'erro')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

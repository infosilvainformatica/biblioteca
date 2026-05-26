from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models import Usuario
from utils import admin_obrigatorio

# ============================================================
# routes/admin.py - Gestão de usuários (apenas admin)
# ============================================================

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route('/usuarios')
@admin_obrigatorio
def usuarios():
    """Lista todos os usuários do sistema."""
    usuarios = Usuario.query.order_by(Usuario.nome).all()
    return render_template('admin/usuarios.html', usuarios=usuarios)


@admin_bp.route('/usuarios/<int:id>/toggle', methods=['POST'])
@admin_obrigatorio
def toggle_usuario(id):
    """Ativa ou desativa um usuário."""
    usuario = Usuario.query.get_or_404(id)
    usuario.ativo = not usuario.ativo
    db.session.commit()
    status = 'ativado' if usuario.ativo else 'desativado'
    flash(f'Usuário {usuario.nome} {status} com sucesso.', 'sucesso')
    return redirect(url_for('admin.usuarios'))


@admin_bp.route('/usuarios/<int:id>/promover', methods=['POST'])
@admin_obrigatorio
def promover(id):
    """Altera o tipo do usuário entre aluno e admin."""
    usuario = Usuario.query.get_or_404(id)
    usuario.tipo = 'admin' if usuario.tipo == 'aluno' else 'aluno'
    db.session.commit()
    flash(f'{usuario.nome} agora é {usuario.tipo}.', 'sucesso')
    return redirect(url_for('admin.usuarios'))

from flask import Flask, render_template
from config import Config
from database import db

# ============================================================
# app.py — Ponto de entrada da aplicação Flask
# ============================================================


def criar_app():
    """Factory Function: cria e configura a aplicação Flask."""

    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # ---- Registra os Blueprints ---- #
    from routes.auth import auth
    from routes.main import main
    from routes.livros import livros_bp
    from routes.emprestimos import emprestimos_bp
    from routes.relatorios import relatorios_bp
    from routes.admin import admin_bp
    from routes.ml import ml_bp

    app.register_blueprint(auth)
    app.register_blueprint(main)
    app.register_blueprint(livros_bp)
    app.register_blueprint(emprestimos_bp)
    app.register_blueprint(relatorios_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(ml_bp)

    # ---- Página de erro 404 personalizada ---- #
    @app.errorhandler(404)
    def pagina_nao_encontrada(e):
        return render_template('404.html'), 404

    # ---- Cria tabelas e popula banco se estiver vazio ---- #
    with app.app_context():
        db.create_all()
        _seed_inicial()

    return app


def _seed_inicial():
    """
    Popula o banco automaticamente na primeira execução.
    Útil para deploy em produção (Railway, Render, etc.)
    onde não rodamos seed.py manualmente.
    """
    from models import Usuario
    if Usuario.query.count() > 0:
        return  # Banco já tem dados, não faz nada

    print("🌱 Banco vazio detectado — populando dados iniciais...")

    from database import db
    from models import Livro, Emprestimo
    from datetime import date, timedelta

    # ---- Usuários ---- #
    admin = Usuario(nome='Professor Admin', email='admin@biblioteca.com', tipo='admin')
    admin.set_senha('admin123')

    alunos = [
        Usuario(nome='Ana Silva',      email='ana@aluno.com'),
        Usuario(nome='Bruno Costa',    email='bruno@aluno.com'),
        Usuario(nome='Carla Mendes',   email='carla@aluno.com'),
        Usuario(nome='Diego Rocha',    email='diego@aluno.com'),
        Usuario(nome='Elena Ferreira', email='elena@aluno.com'),
    ]
    for a in alunos:
        a.set_senha('aluno123')

    db.session.add(admin)
    for a in alunos:
        db.session.add(a)

    # ---- Livros ---- #
    livros = [
        Livro(titulo='Dom Casmurro', autor='Machado de Assis',
              editora='Atica', ano=1899, categoria='Literatura Brasileira',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='O Cortico', autor='Aluisio Azevedo',
              editora='Atica', ano=1890, categoria='Literatura Brasileira',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Vidas Secas', autor='Graciliano Ramos',
              editora='Record', ano=1938, categoria='Literatura Brasileira',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='O Pequeno Principe', autor='Antoine de Saint-Exupery',
              editora='Agir', ano=1943, categoria='Literatura Estrangeira',
              quantidade_total=4, quantidade_disponivel=4),
        Livro(titulo='Harry Potter e a Pedra Filosofal', autor='J.K. Rowling',
              editora='Rocco', ano=1997, categoria='Literatura Estrangeira',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='Matematica: Ensino Medio Vol. 1', autor='Gelson Iezzi',
              editora='Saraiva', ano=2016, categoria='Matematica',
              quantidade_total=5, quantidade_disponivel=5),
        Livro(titulo='Fisica para o Ensino Medio', autor='Halliday',
              editora='LTC', ano=2012, categoria='Ciencias',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='Quimica Geral', autor='Russel',
              editora='Makron', ano=2014, categoria='Ciencias',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Historia do Brasil', autor='Boris Fausto',
              editora='Companhia das Letras', ano=2006, categoria='Historia',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='Python para Iniciantes', autor='Eric Matthes',
              editora='Novatec', ano=2019, categoria='Tecnologia',
              quantidade_total=4, quantidade_disponivel=4),
        Livro(titulo='Logica de Programacao', autor='Nina Forbellone',
              editora='Pearson', ano=2005, categoria='Tecnologia',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='Banco de Dados', autor='Abraham Silberschatz',
              editora='Campus', ano=2012, categoria='Tecnologia',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Sapiens', autor='Yuval Noah Harari',
              editora='Companhia das Letras', ano=2011, categoria='Historia',
              quantidade_total=3, quantidade_disponivel=3),
        Livro(titulo='1984', autor='George Orwell',
              editora='Companhia das Letras', ano=1949, categoria='Literatura Estrangeira',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='O Senhor dos Aneis', autor='J.R.R. Tolkien',
              editora='Martins Fontes', ano=1954, categoria='Literatura Estrangeira',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Turma da Monica - Cidadania', autor='Mauricio de Sousa',
              editora='Globo', ano=2020, categoria='Quadrinhos',
              quantidade_total=5, quantidade_disponivel=5),
        Livro(titulo='Introducao a Filosofia', autor='Marilena Chaui',
              editora='Atica', ano=2009, categoria='Filosofia',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='A Arte da Guerra', autor='Sun Tzu',
              editora='Jardim dos Livros', ano=500, categoria='Filosofia',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Maus', autor='Art Spiegelman',
              editora='Companhia das Letras', ano=1986, categoria='Quadrinhos',
              quantidade_total=2, quantidade_disponivel=2),
        Livro(titulo='Geografia do Brasil', autor='Manuel Correia de Andrade',
              editora='Atica', ano=2010, categoria='Geografia',
              quantidade_total=2, quantidade_disponivel=2),
    ]
    for l in livros:
        db.session.add(l)

    db.session.commit()

    # ---- Empréstimos de exemplo ---- #
    ana   = Usuario.query.filter_by(email='ana@aluno.com').first()
    bruno = Usuario.query.filter_by(email='bruno@aluno.com').first()
    carla = Usuario.query.filter_by(email='carla@aluno.com').first()

    dom      = Livro.query.filter_by(titulo='Dom Casmurro').first()
    principe = Livro.query.filter_by(titulo='O Pequeno Principe').first()
    python_l = Livro.query.filter_by(titulo='Python para Iniciantes').first()
    hp       = Livro.query.filter_by(titulo='Harry Potter e a Pedra Filosofal').first()

    db.session.add(Emprestimo(
        usuario_id=ana.id, livro_id=dom.id,
        data_emprestimo=date.today() - timedelta(days=30),
        data_prevista=date.today() - timedelta(days=16),
        data_devolucao=date.today() - timedelta(days=18),
        status='devolvido'
    ))
    db.session.add(Emprestimo(
        usuario_id=bruno.id, livro_id=principe.id,
        data_emprestimo=date.today() - timedelta(days=5),
        data_prevista=date.today() + timedelta(days=9),
        status='ativo'
    ))
    principe.quantidade_disponivel -= 1

    db.session.add(Emprestimo(
        usuario_id=carla.id, livro_id=python_l.id,
        data_emprestimo=date.today() - timedelta(days=20),
        data_prevista=date.today() - timedelta(days=6),
        status='atrasado'
    ))
    python_l.quantidade_disponivel -= 1

    db.session.add(Emprestimo(
        usuario_id=ana.id, livro_id=hp.id,
        data_emprestimo=date.today() - timedelta(days=3),
        data_prevista=date.today() + timedelta(days=11),
        status='ativo'
    ))
    hp.quantidade_disponivel -= 1

    db.session.commit()
    print("OK! Banco populado com sucesso.")


# Cria a aplicação
app = criar_app()

if __name__ == '__main__':
    print("=" * 50)
    print("  Biblioteca Escolar")
    print("  Acesse: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True)

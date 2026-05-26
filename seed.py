"""
seed.py — Popula o banco com dados de exemplo
Execute UMA VEZ: python seed.py
"""

from app import criar_app
from database import db
from models import Usuario, Livro, Emprestimo
from datetime import date, timedelta


def popular_banco():
    app = criar_app()

    with app.app_context():
        if Usuario.query.count() > 0:
            print("⚠️  O banco já possui dados. Seed ignorado.")
            return

        print("🌱 Criando dados iniciais...")

        # ---- USUÁRIOS ---- #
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

        # ---- LIVROS ---- #
        livros = [
            Livro(titulo='Dom Casmurro', autor='Machado de Assis',
                  editora='Atica', ano=1899, categoria='Literatura Brasileira',
                  quantidade_total=3, quantidade_disponivel=3,
                  descricao='Classico da literatura brasileira do Realismo.'),

            Livro(titulo='O Cortico', autor='Aluisio Azevedo',
                  editora='Atica', ano=1890, categoria='Literatura Brasileira',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='Vidas Secas', autor='Graciliano Ramos',
                  editora='Record', ano=1938, categoria='Literatura Brasileira',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='O Pequeno Principe', autor='Antoine de Saint-Exupery',
                  editora='Agir', ano=1943, categoria='Literatura Estrangeira',
                  quantidade_total=4, quantidade_disponivel=4,
                  descricao='Uma das obras mais lidas do mundo.'),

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

            Livro(titulo='Geografia do Brasil', autor='Manuel Correia de Andrade',
                  editora='Atica', ano=2010, categoria='Geografia',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='Introducao a Filosofia', autor='Marilena Chaui',
                  editora='Atica', ano=2009, categoria='Filosofia',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='Python para Iniciantes', autor='Eric Matthes',
                  editora='Novatec', ano=2019, categoria='Tecnologia',
                  quantidade_total=4, quantidade_disponivel=4,
                  descricao='Guia completo para aprender Python do zero.'),

            Livro(titulo='Logica de Programacao', autor='Nina Forbellone',
                  editora='Pearson', ano=2005, categoria='Tecnologia',
                  quantidade_total=3, quantidade_disponivel=3),

            Livro(titulo='Banco de Dados', autor='Abraham Silberschatz',
                  editora='Campus', ano=2012, categoria='Tecnologia',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='Turma da Monica - Cidadania', autor='Mauricio de Sousa',
                  editora='Globo', ano=2020, categoria='Quadrinhos',
                  quantidade_total=5, quantidade_disponivel=5),

            Livro(titulo='Maus', autor='Art Spiegelman',
                  editora='Companhia das Letras', ano=1986, categoria='Quadrinhos',
                  quantidade_total=2, quantidade_disponivel=2),

            Livro(titulo='A Arte da Guerra', autor='Sun Tzu',
                  editora='Jardim dos Livros', ano=500, categoria='Filosofia',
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
        ]

        for l in livros:
            db.session.add(l)

        db.session.commit()

        # ---- EMPRESTIMOS DE EXEMPLO ---- #
        ana   = Usuario.query.filter_by(email='ana@aluno.com').first()
        bruno = Usuario.query.filter_by(email='bruno@aluno.com').first()
        carla = Usuario.query.filter_by(email='carla@aluno.com').first()

        dom          = Livro.query.filter_by(titulo='Dom Casmurro').first()
        principe     = Livro.query.filter_by(titulo='O Pequeno Principe').first()
        python_livro = Livro.query.filter_by(titulo='Python para Iniciantes').first()
        hp           = Livro.query.filter_by(titulo='Harry Potter e a Pedra Filosofal').first()

        emp1 = Emprestimo(
            usuario_id=ana.id, livro_id=dom.id,
            data_emprestimo=date.today() - timedelta(days=30),
            data_prevista=date.today() - timedelta(days=16),
            data_devolucao=date.today() - timedelta(days=18),
            status='devolvido'
        )

        emp2 = Emprestimo(
            usuario_id=bruno.id, livro_id=principe.id,
            data_emprestimo=date.today() - timedelta(days=5),
            data_prevista=date.today() + timedelta(days=9),
            status='ativo'
        )
        principe.quantidade_disponivel -= 1

        emp3 = Emprestimo(
            usuario_id=carla.id, livro_id=python_livro.id,
            data_emprestimo=date.today() - timedelta(days=20),
            data_prevista=date.today() - timedelta(days=6),
            status='atrasado'
        )
        python_livro.quantidade_disponivel -= 1

        emp4 = Emprestimo(
            usuario_id=ana.id, livro_id=hp.id,
            data_emprestimo=date.today() - timedelta(days=3),
            data_prevista=date.today() + timedelta(days=11),
            status='ativo'
        )
        hp.quantidade_disponivel -= 1

        db.session.add_all([emp1, emp2, emp3, emp4])
        db.session.commit()

        print("OK! Dados criados com sucesso!")
        print()
        print("=" * 42)
        print("  USUARIOS DE TESTE")
        print("=" * 42)
        print("  Admin:")
        print("     E-mail: admin@biblioteca.com")
        print("     Senha:  admin123")
        print()
        print("  Alunos (senha: aluno123):")
        print("     ana@aluno.com")
        print("     bruno@aluno.com")
        print("     carla@aluno.com")
        print("     diego@aluno.com")
        print("     elena@aluno.com")
        print("=" * 42)
        print()
        print("Execute: python app.py")
        print("Acesse:  http://localhost:5000")


if __name__ == '__main__':
    popular_banco()

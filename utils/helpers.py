from datetime import date, timedelta

# ============================================================
# utils/helpers.py - Funções auxiliares reutilizáveis
# ============================================================


def calcular_data_prevista(dias=14):
    """
    Calcula a data de devolução prevista.
    Por padrão, são 14 dias a partir de hoje.
    """
    return date.today() + timedelta(days=dias)


def formatar_data(data):
    """Formata uma data para o padrão brasileiro (DD/MM/AAAA)."""
    if data is None:
        return '—'
    return data.strftime('%d/%m/%Y')


def categorias_disponiveis():
    """Retorna a lista de categorias de livros."""
    return [
        'Literatura Brasileira',
        'Literatura Estrangeira',
        'Ciências',
        'Matemática',
        'História',
        'Geografia',
        'Filosofia',
        'Tecnologia',
        'Arte',
        'Quadrinhos',
        'Outros',
    ]

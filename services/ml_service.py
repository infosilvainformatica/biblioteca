"""
services/ml_service.py — Serviço de Machine Learning
============================================================
Sprint 7: Análise de dados e recomendações simples.

Conceitos ensinados aqui:
- Pandas: manipulação de dados em tabelas (DataFrames)
- NumPy: operações numéricas
- Scikit-learn: algoritmos de ML prontos para usar
- Separação de responsabilidades: lógica de ML fora das rotas
============================================================
"""

# Importações de ML — tratamos o caso de não estarem instaladas
try:
    import pandas as pd
    import numpy as np
    from sklearn.preprocessing import LabelEncoder
    from sklearn.neighbors import NearestNeighbors
    ML_DISPONIVEL = True
except ImportError:
    ML_DISPONIVEL = False


def verificar_ml():
    """Retorna True se as bibliotecas de ML estão instaladas."""
    return ML_DISPONIVEL


# ============================================================
# ANÁLISE 1: Estatísticas gerais com Pandas
# ============================================================

def estatisticas_gerais(emprestimos, livros):
    """
    Usa Pandas para calcular estatísticas do acervo.

    Pandas é uma biblioteca para trabalhar com dados em tabelas.
    Um DataFrame é como uma planilha do Excel dentro do Python.

    Parâmetros:
        emprestimos: lista de objetos Emprestimo do banco
        livros: lista de objetos Livro do banco

    Retorna:
        dict com estatísticas calculadas
    """
    if not ML_DISPONIVEL:
        return {'erro': 'Pandas não instalado'}

    if not emprestimos:
        return {'erro': 'Sem dados suficientes para análise'}

    # ---- Cria um DataFrame com os dados de empréstimos ---- #
    # Convertemos os objetos Python em um dicionário de listas
    dados = {
        'livro_id':       [e.livro_id for e in emprestimos],
        'livro_titulo':   [e.livro.titulo for e in emprestimos],
        'livro_categoria':[e.livro.categoria for e in emprestimos],
        'usuario_id':     [e.usuario_id for e in emprestimos],
        'usuario_nome':   [e.usuario.nome for e in emprestimos],
        'data_emprestimo':[e.data_emprestimo for e in emprestimos],
        'data_prevista':  [e.data_prevista for e in emprestimos],
        'data_devolucao': [e.data_devolucao for e in emprestimos],
        'status':         [e.status for e in emprestimos],
        'atrasado':       [e.esta_atrasado() or e.status == 'atrasado'
                           for e in emprestimos],
    }

    # Cria o DataFrame — pense nele como uma planilha
    df = pd.DataFrame(dados)

    # ---- Calcula duração dos empréstimos devolvidos ---- #
    df_devolvidos = df[df['status'] == 'devolvido'].copy()

    if not df_devolvidos.empty:
        df_devolvidos['duracao'] = (
            pd.to_datetime(df_devolvidos['data_devolucao']) -
            pd.to_datetime(df_devolvidos['data_emprestimo'])
        ).dt.days
        duracao_media = round(df_devolvidos['duracao'].mean(), 1)
        duracao_max   = int(df_devolvidos['duracao'].max())
        duracao_min   = int(df_devolvidos['duracao'].min())
    else:
        duracao_media = duracao_max = duracao_min = 0

    # ---- Top categorias mais emprestadas ---- #
    top_categorias = (
        df.groupby('livro_categoria')
          .size()
          .reset_index(name='total')
          .sort_values('total', ascending=False)
          .head(5)
    )
    # Converte para lista de dicionários (fácil de usar no template)
    categorias_lista = top_categorias.to_dict('records')

    # ---- Taxa de atraso geral ---- #
    total = len(df)
    atrasados = df['atrasado'].sum()
    taxa_atraso = round((atrasados / total) * 100, 1) if total > 0 else 0

    # ---- Empréstimos por dia da semana ---- #
    df['dia_semana'] = pd.to_datetime(df['data_emprestimo']).dt.day_name()
    dias_pt = {
        'Monday': 'Segunda', 'Tuesday': 'Terça', 'Wednesday': 'Quarta',
        'Thursday': 'Quinta', 'Friday': 'Sexta',
        'Saturday': 'Sábado', 'Sunday': 'Domingo'
    }
    df['dia_semana_pt'] = df['dia_semana'].map(dias_pt)
    por_dia = df.groupby('dia_semana_pt').size().to_dict()

    return {
        'total_emprestimos': total,
        'taxa_atraso': taxa_atraso,
        'duracao_media': duracao_media,
        'duracao_max': duracao_max,
        'duracao_min': duracao_min,
        'top_categorias': categorias_lista,
        'por_dia': por_dia,
    }


# ============================================================
# ANÁLISE 2: Previsão de atraso com regras simples
# ============================================================

def prever_risco_atraso(emprestimos_usuario):
    """
    Analisa o histórico de um usuário e prevê o risco de atraso.

    Este é um exemplo de Machine Learning baseado em REGRAS —
    o tipo mais simples e didático de ML.

    Parâmetros:
        emprestimos_usuario: lista de empréstimos do usuário

    Retorna:
        dict com nível de risco e justificativa
    """
    if not emprestimos_usuario:
        return {
            'nivel': 'desconhecido',
            'cor': 'neutro',
            'mensagem': 'Primeiro empréstimo — sem histórico.',
            'score': 0
        }

    total = len(emprestimos_usuario)
    atrasados = sum(1 for e in emprestimos_usuario
                    if e.status == 'atrasado' or
                    (e.status == 'devolvido' and e.data_devolucao and
                     e.data_devolucao > e.data_prevista))

    # Taxa de atraso do usuário (0.0 a 1.0)
    taxa = atrasados / total if total > 0 else 0
    score = round(taxa * 100)  # 0% = nunca atrasou, 100% = sempre atrasou

    # ----------------------------------------------------------------
    # Classificação por regras (Decision Rules — técnica de ML simples)
    #
    # REGRA 1: score alto (>= 67%) classifica como ALTO imediatamente,
    #          independente do tamanho do histórico. Se o único
    #          empréstimo que o aluno fez foi com atraso, é um sinal.
    #
    # REGRA 2: score zero com histórico pequeno = "desconhecido"
    #          (nunca atrasou, mas só temos 1 amostra — inconclusivo).
    #
    # REGRA 3: com 2+ empréstimos, aplica as faixas normais de risco.
    # ----------------------------------------------------------------

    # Regra 1 — risco alto detectado mesmo com poucos dados
    if score >= 67:
        sufixo = ' (poucos dados, mas sinal de alerta)' if total < 3 else ''
        return {
            'nivel': 'alto',
            'cor': 'perigo',
            'mensagem': f'Atrasou em {atrasados} de {total} empréstimo(s) ({score}%).{sufixo}',
            'score': score
        }

    # Regra 2 — histórico insuficiente e sem atrasos: inconclusivo
    if total < 2 and score == 0:
        return {
            'nivel': 'desconhecido',
            'cor': 'neutro',
            'mensagem': f'Histórico insuficiente ({total} empréstimo). Sem atrasos até agora.',
            'score': score
        }

    # Regra 3 — faixas normais para quem tem histórico suficiente
    if taxa == 0:
        return {
            'nivel': 'baixo',
            'cor': 'sucesso',
            'mensagem': f'Excelente! Nunca atrasou em {total} empréstimo(s).',
            'score': score
        }
    elif taxa <= 0.33:
        return {
            'nivel': 'médio',
            'cor': 'aviso',
            'mensagem': f'Atrasou em {atrasados} de {total} empréstimos ({score}%).',
            'score': score
        }
    else:
        return {
            'nivel': 'alto',
            'cor': 'perigo',
            'mensagem': f'Histórico de atrasos: {atrasados} de {total} ({score}%). Atenção!',
            'score': score
        }


# ============================================================
# ANÁLISE 3: Recomendação de livros (KNN — K vizinhos mais próximos)
# ============================================================

def recomendar_livros(livro_atual, todos_os_livros, n_recomendacoes=4):
    """
    Recomenda livros similares usando KNN (K-Nearest Neighbors).

    KNN é um algoritmo de ML que encontra os itens mais "próximos"
    com base em características (features).

    Aqui usamos:
    - Categoria do livro (codificada como número)
    - Quantidade de empréstimos (popularidade)

    Parâmetros:
        livro_atual: objeto Livro que o usuário está vendo
        todos_os_livros: lista com todos os livros do banco
        n_recomendacoes: quantos livros recomendar

    Retorna:
        lista de livros recomendados
    """
    if not ML_DISPONIVEL:
        return []

    # Precisamos de pelo menos 3 livros para recomendar
    if len(todos_os_livros) < 3:
        return []

    # ---- Prepara os dados para o algoritmo ---- #
    # Cria um DataFrame com as features (características) de cada livro
    dados = {
        'id':        [l.id for l in todos_os_livros],
        'categoria': [l.categoria for l in todos_os_livros],
        'emprestimos':[len(l.emprestimos) for l in todos_os_livros],
        'disponivel': [int(l.esta_disponivel()) for l in todos_os_livros],
    }
    df = pd.DataFrame(dados)

    # ---- Codifica categoria como número ---- #
    # Algoritmos de ML trabalham com números, não texto.
    # LabelEncoder converte: 'Tecnologia'→0, 'Historia'→1, etc.
    encoder = LabelEncoder()
    df['categoria_num'] = encoder.fit_transform(df['categoria'])

    # ---- Features usadas pelo KNN ---- #
    features = df[['categoria_num', 'emprestimos', 'disponivel']].values

    # ---- Treina o modelo KNN ---- #
    # n_neighbors = quantos vizinhos olhar (mais que os que precisamos)
    k = min(n_recomendacoes + 1, len(todos_os_livros))
    modelo = NearestNeighbors(n_neighbors=k, metric='euclidean')
    modelo.fit(features)

    # ---- Encontra o índice do livro atual no DataFrame ---- #
    try:
        idx_atual = df[df['id'] == livro_atual.id].index[0]
    except IndexError:
        return []

    # ---- Busca os vizinhos mais próximos ---- #
    # distances = quão "longe" cada vizinho está
    # indices = posições dos vizinhos no DataFrame
    distancias, indices = modelo.kneighbors([features[idx_atual]])

    # ---- Monta a lista de recomendados (excluindo o livro atual) ---- #
    recomendados = []
    for i in indices[0]:
        livro_id = df.iloc[i]['id']
        if livro_id != livro_atual.id:
            # Encontra o objeto Livro correspondente
            livro_rec = next((l for l in todos_os_livros if l.id == livro_id), None)
            if livro_rec:
                recomendados.append(livro_rec)

    return recomendados[:n_recomendacoes]


# ============================================================
# ANÁLISE 4: Livros mais populares por categoria (ranking)
# ============================================================

def ranking_por_categoria(emprestimos):
    """
    Usa Pandas para criar um ranking de popularidade por categoria.

    Parâmetros:
        emprestimos: todos os empréstimos do banco

    Retorna:
        dict: {categoria: [lista de livros ordenados por empréstimos]}
    """
    if not ML_DISPONIVEL or not emprestimos:
        return {}

    dados = {
        'categoria': [e.livro.categoria for e in emprestimos],
        'titulo':    [e.livro.titulo for e in emprestimos],
        'autor':     [e.livro.autor for e in emprestimos],
        'livro_id':  [e.livro_id for e in emprestimos],
    }
    df = pd.DataFrame(dados)

    # Conta empréstimos por livro dentro de cada categoria
    ranking = (
        df.groupby(['categoria', 'titulo', 'autor', 'livro_id'])
          .size()
          .reset_index(name='total_emprestimos')
          .sort_values(['categoria', 'total_emprestimos'], ascending=[True, False])
    )

    # Transforma em dicionário por categoria
    resultado = {}
    for categoria in ranking['categoria'].unique():
        grupo = ranking[ranking['categoria'] == categoria].head(3)
        resultado[categoria] = grupo.to_dict('records')

    return resultado

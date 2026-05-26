# 📚 Sistema de Biblioteca Escolar

> Projeto educacional Full Stack desenvolvido com Python, Flask, SQLite, HTML, CSS e JavaScript puro.
> Criado para o curso **Desenvolvedor Full Stack — Senac**, UC 2: Construir aplicações back-end.

---

## 🎯 Objetivo do Projeto

Este sistema simula uma biblioteca escolar real, onde é possível:

- Cadastrar e gerenciar livros
- Realizar login com diferentes perfis (admin e aluno)
- Controlar empréstimos e devoluções
- Visualizar relatórios e estatísticas

O foco é **educacional**: o código é comentado, organizado e construído em etapas (sprints).

---

## 🛠️ Tecnologias Utilizadas

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.10+ |
| Framework web | Flask |
| Banco de dados | SQLite |
| ORM | SQLAlchemy |
| Front-end | HTML + CSS puro + JavaScript puro |

---

## 🗂️ Estrutura de Pastas

```
biblioteca/
│
├── app.py              ← Ponto de entrada da aplicação
├── config.py           ← Configurações (banco, chave secreta, etc.)
├── database.py         ← Instância do SQLAlchemy
├── seed.py             ← Popula o banco com dados de exemplo
├── requirements.txt    ← Dependências Python
│
├── models/             ← Representação das tabelas do banco
│   ├── usuario.py      ← Tabela de usuários
│   ├── livro.py        ← Tabela de livros
│   └── emprestimo.py   ← Tabela de empréstimos
│
├── routes/             ← Rotas (URLs) da aplicação
│   ├── auth.py         ← Login, logout, cadastro, perfil
│   ├── main.py         ← Dashboard
│   ├── livros.py       ← CRUD de livros + API JSON
│   ├── emprestimos.py  ← Empréstimos e devoluções
│   ├── relatorios.py   ← Relatórios e estatísticas
│   └── admin.py        ← Gerenciamento de usuários
│
├── templates/          ← Páginas HTML (Jinja2)
│   ├── base.html       ← Layout principal (sidebar, topbar)
│   ├── auth/           ← Login, registro, perfil
│   ├── main/           ← Dashboard
│   ├── books/          ← Listagem, formulário, detalhe
│   ├── loans/          ← Empréstimos
│   ├── reports/        ← Relatórios
│   └── admin/          ← Gestão de usuários
│
├── static/             ← Arquivos estáticos
│   ├── css/style.css   ← Estilo visual completo
│   └── js/main.js      ← JavaScript (alertas, Fetch API, validações)
│
└── utils/              ← Funções auxiliares
    ├── decorators.py   ← Proteção de rotas (login, admin)
    └── helpers.py      ← Funções reutilizáveis
```

---

## 🚀 Como Executar (Windows)

### Primeira vez (configuração completa)

1. Certifique-se de ter o **Python 3.10+** instalado
   - Verifique: abra o terminal e digite `python --version`
   - Download: https://python.org

2. Abra o terminal na pasta do projeto

3. Execute o script de configuração:
```
iniciar.bat
```

Esse script faz tudo automaticamente:
- Cria o ambiente virtual
- Instala as dependências
- Popula o banco com dados de exemplo
- Inicia o servidor

4. Acesse no navegador: **http://localhost:5000**

---

### Próximas vezes (já configurado)

```
executar.bat
```

Ou manualmente:
```bash
venv\Scripts\activate
python app.py
```

---

## 👤 Usuários de Teste

Após rodar o `seed.py`, os seguintes usuários estarão disponíveis:

| Tipo | E-mail | Senha |
|------|--------|-------|
| **Admin** | admin@biblioteca.com | admin123 |
| Aluno | ana@aluno.com | aluno123 |
| Aluno | bruno@aluno.com | aluno123 |
| Aluno | carla@aluno.com | aluno123 |
| Aluno | diego@aluno.com | aluno123 |
| Aluno | elena@aluno.com | aluno123 |

---

## 📋 Funcionalidades por Perfil

### 👤 Aluno
- ✅ Login e logout
- ✅ Editar perfil
- ✅ Ver acervo de livros
- ✅ Buscar e filtrar livros
- ✅ Ver seus próprios empréstimos

### ⭐ Administrador (todas as do aluno +)
- ✅ Cadastrar, editar e excluir livros
- ✅ Gerenciar todos os usuários
- ✅ Realizar empréstimos
- ✅ Registrar devoluções
- ✅ Ver todos os empréstimos
- ✅ Relatórios completos

---

## 📦 Dependências

```
Flask==3.0.3
Flask-SQLAlchemy==3.1.1
Werkzeug==3.0.3
pandas==2.2.2
numpy==1.26.4
scikit-learn==1.5.1
matplotlib==3.9.1
```

---

## 🗓️ Sprints do Projeto

| Sprint | Conteúdo |
|--------|----------|
| Sprint 1 | Estrutura, Flask básico, templates, CSS |
| Sprint 2 | Banco SQLite, modelos, CRUD de livros |
| Sprint 3 | Usuários, login/logout, sessões |
| Sprint 4 | Sistema de empréstimos |
| Sprint 5 | Relatórios, filtros, dashboard |
| Sprint 6 | Segurança, validações, erros |
| Sprint 7 | Machine Learning básico (Pandas, Scikit-learn) |

---

## 🔐 Segurança Implementada

- Senhas armazenadas com hash (Werkzeug)
- Sessões do servidor Flask
- Decoradores de proteção de rota
- Validação de formulários no servidor
- Diferenciação de perfis (admin / aluno)

---

## 💡 Conceitos Ensinados

- Programação Orientada a Objetos (models com classes)
- MVC simplificado (models + routes + templates)
- SQL com SQLAlchemy (ORM)
- Blueprint (organização de rotas)
- Jinja2 (templates dinâmicos)
- Fetch API (JavaScript + Flask)
- Sessões e autenticação
- Decoradores Python

---

*Desenvolvido para fins educacionais — Curso Desenvolvedor Full Stack Senac*

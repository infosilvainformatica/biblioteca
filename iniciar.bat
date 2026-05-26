@echo off
chcp 65001 >nul
echo ============================================
echo   Biblioteca Escolar - Configuracao Inicial
echo ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao encontrado.
    echo Instale Python 3.10, 3.11, 3.12 ou 3.13 em: python.org
    pause
    exit /b 1
)

echo Python encontrado:
python --version

if exist venv (
    echo Removendo ambiente virtual antigo...
    rmdir /s /q venv
)

echo.
echo [1/4] Criando ambiente virtual...
python -m venv venv
if errorlevel 1 (
    echo ERRO ao criar ambiente virtual.
    pause
    exit /b 1
)

echo [2/4] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo [3/4] Instalando Flask e dependencias principais...
python -m pip install --upgrade pip --quiet
python -m pip install Flask Flask-SQLAlchemy Werkzeug
if errorlevel 1 (
    echo ERRO ao instalar Flask.
    pause
    exit /b 1
)

echo Instalando pandas, numpy, scikit-learn...
python -m pip install pandas numpy scikit-learn matplotlib
if errorlevel 1 (
    echo AVISO: pandas/numpy/sklearn nao instalados.
    echo O sistema funciona sem eles por enquanto.
    echo Eles serao necessarios apenas na Sprint 7.
)

echo.
echo [4/4] Criando banco de dados com dados de exemplo...
python seed.py
if errorlevel 1 (
    echo ERRO ao executar seed.py
    pause
    exit /b 1
)

echo.
echo ============================================
echo   Pronto! Acesse: http://localhost:5000
echo   Para parar o servidor: CTRL+C
echo ============================================
echo.
python app.py
pause

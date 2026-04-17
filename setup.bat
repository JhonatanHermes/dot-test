@echo off
echo Criando ambiente virtual Python...
python -m venv venv
if %errorlevel% neq 0 (
    echo Erro ao criar venv. Verifique se o Python esta no PATH.
    pause
    exit /b
)

echo Ativando ambiente e instalando dependencias...
call venv\Scripts\activate
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Erro ao instalar dependencias.
    pause
    exit /b
)

echo.
echo Tudo pronto! Para rodar a API, use:
echo uvicorn app.main:app --reload
echo.
pause

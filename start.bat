@echo off
echo ========================================
echo   BioTraining SaaS - Setup Automatico
echo ========================================
echo.

REM Verificar si existe .env
if exist .env (
    echo [OK] Archivo .env ya existe
) else (
    echo [!] Creando archivo .env...
    copy .env.example .env
    echo [OK] Archivo .env creado
    echo.
    echo IMPORTANTE: Edita .env y configura:
    echo   - N8N_API_URL
    echo   - N8N_API_KEY
    echo.
    pause
)

echo.
echo Verificando Docker...
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker no esta instalado
    echo.
    echo Instala Docker Desktop desde:
    echo https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)
echo [OK] Docker instalado

echo.
echo Verificando Docker Compose...
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker Compose no esta instalado
    pause
    exit /b 1
)
echo [OK] Docker Compose instalado

echo.
echo ========================================
echo   Iniciando BioTraining SaaS
echo ========================================
echo.
echo Esto puede tomar unos minutos la primera vez...
echo.

docker-compose up -d --build

if errorlevel 1 (
    echo.
    echo [ERROR] Hubo un problema al iniciar
    echo Ver logs con: docker-compose logs -f app
    pause
    exit /b 1
)

echo.
echo ========================================
echo   EXITO! Aplicacion iniciada
echo ========================================
echo.
echo La aplicacion esta corriendo en:
echo   http://localhost:8000
echo.
echo Ver logs en tiempo real:
echo   docker-compose logs -f app
echo.
echo Detener aplicacion:
echo   docker-compose down
echo.
pause

REM Abrir navegador automaticamente
start http://localhost:8000

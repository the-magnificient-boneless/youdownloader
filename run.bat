@echo off
REM Instalador ultra-simple que evita el problema de pyaudioop

echo ============================================================
echo   YOUTUBE AUDIO DOWNLOADER - INSTALACION SIMPLE
echo ============================================================
echo.
echo Esta version evita problemas con pyaudioop usando solo yt-dlp
echo.

REM Variables
set "VENV_NAME=venv"
set "PYTHON_FILE=main.py"

REM Verificar archivo
if not exist "%PYTHON_FILE%" (
    echo [ERROR] %PYTHON_FILE% no encontrado.
    pause
    exit /b 1
)

REM Detectar Python
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python"
) else (
    py -3 --version >nul 2>&1
    if %errorlevel% equ 0 (
        set "PYTHON_CMD=py -3"
    ) else (
        echo [ERROR] Python no encontrado
        pause
        exit /b 1
    )
)

echo [INFO] Usando: %PYTHON_CMD%

REM Rutas
set "VENV_PYTHON=%CD%\%VENV_NAME%\Scripts\python.exe"
set "VENV_PIP=%CD%\%VENV_NAME%\Scripts\pip.exe"

REM Crear entorno virtual si no existe
if not exist "%VENV_NAME%" (
    echo [INFO] Creando entorno virtual...
    %PYTHON_CMD% -m venv "%VENV_NAME%"
    if %errorlevel% neq 0 (
        echo [ERROR] Fallo crear entorno virtual
        pause
        exit /b 1
    )
) else (
    echo [INFO] Usando entorno virtual existente: %VENV_NAME%
)

REM Instalar dependencias solo si no existen
"%VENV_PYTHON%" -m pip show yt-dlp >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] Instalando dependencias necesarias...
    "%VENV_PYTHON%" -m pip install --upgrade pip
    "%VENV_PYTHON%" -m pip install yt-dlp
) else (
    echo [INFO] Dependencias ya instaladas, saltando...
)

REM Verificar yt-dlp
"%VENV_PYTHON%" -c "import yt_dlp; print('✓ yt-dlp version:', yt_dlp.version.__version__)" || (
    echo [ERROR] yt-dlp no funciona correctamente
    pause
    exit /b 1
)

REM Verificar FFmpeg (opcional)
ffmpeg -version >nul 2>&1
if %errorlevel% equ 0 (
    echo [INFO] ✓ FFmpeg disponible
) else (
    echo [WARNING] FFmpeg no encontrado - necesario para conversion
    echo           Instala desde: https://ffmpeg.org/
    echo           O ejecuta: winget install FFmpeg
)

echo.
echo ============================================================
echo   INSTALACION COMPLETA
echo ============================================================
echo.
echo Ejecutando aplicacion simple...
echo.

"%VENV_PYTHON%" "%PYTHON_FILE%"

echo.
echo Aplicacion cerrada.
pause

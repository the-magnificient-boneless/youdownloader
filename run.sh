#!/usr/bin/env bash
# Instalador ultra-simple para Linux/Mac que evita el problema de pyaudioop

echo "============================================================"
echo "  YOUTUBE AUDIO DOWNLOADER - INSTALACION SIMPLE"
echo "============================================================"
echo
echo "Esta version evita problemas con pyaudioop usando solo yt-dlp"
echo

# Variables
VENV_NAME="venv"
PYTHON_FILE="main.py"

# Verificar archivo
if [ ! -f "$PYTHON_FILE" ]; then
    echo "[ERROR] $PYTHON_FILE no encontrado."
    exit 1
fi

# Detectar Python (prefiere python3)
if command -v python3 &>/dev/null; then
    PYTHON_CMD="python3"
elif command -v python &>/dev/null; then
    PYTHON_CMD="python"
else
    echo "[ERROR] Python no encontrado"
    exit 1
fi

echo "[INFO] Usando: $PYTHON_CMD"

# Rutas
VENV_PYTHON="$PWD/$VENV_NAME/bin/python"
VENV_PIP="$PWD/$VENV_NAME/bin/pip"

# Crear entorno virtual si no existe
if [ ! -d "$VENV_NAME" ]; then
    echo "[INFO] Creando entorno virtual..."
    $PYTHON_CMD -m venv "$VENV_NAME"
    if [ $? -ne 0 ]; then
        echo "[ERROR] Fallo al crear entorno virtual"
        exit 1
    fi
else
    echo "[INFO] Usando entorno virtual existente: $VENV_NAME"
fi

# Instalar dependencias solo si no existen
$VENV_PYTHON -m pip show yt-dlp >/dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "[INFO] Instalando dependencias necesarias..."
    $VENV_PYTHON -m pip install --upgrade pip
    $VENV_PYTHON -m pip install yt-dlp
else
    echo "[INFO] Dependencias ya instaladas, saltando..."
fi

# Verificar yt-dlp
$VENV_PYTHON -c "import yt_dlp; print('✓ yt-dlp version:', yt_dlp.version.__version__)" || {
    echo "[ERROR] yt-dlp no funciona correctamente"
    exit 1
}

# Verificar FFmpeg
if command -v ffmpeg &>/dev/null; then
    echo "[INFO] ✓ FFmpeg disponible"
else
    echo "[WARNING] FFmpeg no encontrado - necesario para conversion"
    echo "           Instala con: sudo apt install ffmpeg   (Debian/Ubuntu)"
    echo "                      o: brew install ffmpeg      (MacOS)"
fi

echo
echo "============================================================"
echo "  INSTALACION COMPLETA"
echo "============================================================"
echo
echo "Ejecutando aplicacion simple..."
echo

$VENV_PYTHON "$PYTHON_FILE"

echo
echo "Aplicacion cerrada."

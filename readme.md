# YouTube Audio Downloader

Una aplicación con interfaz gráfica para descargar audio de YouTube en formato WAV.

## 🚀 Instalación Automática

### Linux/macOS
```bash
# Dar permisos de ejecución al script
chmod +x setup_and_run.sh

# Ejecutar el script
./setup_and_run.sh
```

### Windows
```cmd
# Ejecutar el script (doble clic o desde cmd)
run.bat
```

## 📋 Lo que hace el script automáticamente

✅ **Verifica Python** - Detecta si Python está instalado
✅ **Verifica FFmpeg** - Comprueba si FFmpeg está disponible (necesario para conversión de audio)
✅ **Crea entorno virtual** - Si no existe, lo crea; si existe, lo activa
✅ **Instala dependencias** - Solo si no están ya instaladas (`yt-dlp`, `pydub`)
✅ **Ejecuta la aplicación** - Inicia la interfaz gráfica

## 🔧 Requisitos del Sistema

### Dependencias Principales
- **Python 3.7+** (requerido)
- **FFmpeg** (recomendado para conversión de audio)

### Instalación de FFmpeg

#### Windows
```cmd
# Opción 1: Chocolatey
choco install ffmpeg

# Opción 2: winget
winget install FFmpeg

# Opción 3: Manual
# Descargar desde https://ffmpeg.org/download.html
# Extraer y agregar bin/ al PATH del sistema
```

#### Linux
```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# CentOS/RHEL
sudo yum install ffmpeg

# Arch Linux
sudo pacman -S ffmpeg
```

#### macOS
```bash
# Homebrew
brew install ffmpeg
```

## 🎯 Características

- **Interfaz gráfica intuitiva** con tkinter
- **Descarga automática** del mejor audio disponible
- **Conversión a WAV** automática
- **Selector de carpeta** personalizable
- **Vista previa** de información del video
- **Manejo de errores** robusto
- **Multihilo** - no bloquea la interfaz durante descargas

## 🖥️ Uso de la Aplicación

1. **Pegar URL de YouTube** en el campo correspondiente
2. **Seleccionar carpeta de destino** (opcional, usa Downloads por defecto)
3. **Obtener información** del video (opcional, para preview)
4. **Hacer clic en "Descargar Audio"** para iniciar descarga
5. **Esperar** - la conversión a WAV es automática


### Error: "Python no encontrado"
- **Linux**: `sudo apt install python3 python3-pip python3-venv`
- **Windows**: Descargar desde [python.org](https://python.org) y marcar "Add to PATH"

### Error: "FFmpeg no encontrado"
- Instalar FFmpeg según las instrucciones de tu sistema operativo
- La aplicación puede funcionar sin FFmpeg, pero con limitaciones de conversión


## 📝 Notas Adicionales


- **Dependencias inteligentes**: Solo instala lo que falta
- **Multiplataforma**: Funciona en Windows, Linux y macOS
- **Seguridad**: No almacena URLs ni datos personales

## ⚖️ Uso Responsable

Esta herramienta es para uso personal y educativo. Respeta los términos de servicio de YouTube y las leyes de copyright de tu país.

## 🔄 Actualización

Para actualizar las dependencias, simplemente ejecuta el script nuevamente. Detectará automáticamente qué necesita actualizar.

---

**¡Disfruta descargando tu música favorita! 🎵**
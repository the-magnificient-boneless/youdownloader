import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys
from pathlib import Path
import subprocess
import re
import venv

try:
    import yt_dlp
except ImportError as e:
    print(f"Error: {e}")
    print("Instala yt-dlp: pip install yt-dlp")
    sys.exit(1)


# --- 🔹 Crear o activar venv ---
def ensure_venv():
    venv_path = Path("venv")
    if not venv_path.exists():
        print("⚙️  Creando entorno virtual en ./venv ...")
        venv.EnvBuilder(with_pip=True).create(str(venv_path))

    if os.name == "nt":  # Windows
        activate_script = venv_path / "Scripts" / "activate_this.py"
    else:  # Linux / Mac
        activate_script = venv_path / "bin" / "activate_this.py"

    if activate_script.exists():
        with open(activate_script) as f:
            exec(f.read(), {"__file__": str(activate_script)})
        print("✅ Entorno virtual activado:", venv_path)


ensure_venv()


class YouTubeAudioDownloaderSimple:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Audio Downloader")
        self.root.geometry("700x500")
        self.root.configure(bg="#f0f0f0")

        self.output_folder = tk.StringVar()
        self.url = tk.StringVar()
        self.downloading = False
        self.last_clipboard = ""  # Para detectar cambios en clipboard

        style = ttk.Style()
        style.theme_use("clam")

        self.setup_ui()
        self.url_entry.focus_set()

        # --- 🔹 Arrancar monitoreo del portapapeles
        self.check_clipboard()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="30")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        row = 0
        title_label = ttk.Label(
            main_frame,
            text="🎵 YouTube Audio Downloader",
            font=("Arial", 20, "bold"),
        )
        title_label.grid(row=row, column=0, columnspan=3, pady=(0, 30))
        row += 1

        url_label = ttk.Label(
            main_frame, text="URL de YouTube:", font=("Arial", 12, "bold")
        )
        url_label.grid(row=row, column=0, sticky=tk.W, pady=(0, 15))

        self.url_entry = ttk.Entry(
            main_frame, textvariable=self.url, width=50, font=("Arial", 11)
        )
        self.url_entry.grid(
            row=row,
            column=1,
            columnspan=2,
            sticky=(tk.W, tk.E),
            pady=(0, 15),
            padx=(15, 0),
        )
        row += 1

        folder_label = ttk.Label(
            main_frame, text="Carpeta de salida:", font=("Arial", 12, "bold")
        )
        folder_label.grid(row=row, column=0, sticky=tk.W, pady=(0, 15))

        self.folder_entry = ttk.Entry(
            main_frame, textvariable=self.output_folder, width=35, font=("Arial", 11)
        )
        self.folder_entry.grid(
            row=row,
            column=1,
            sticky=(tk.W, tk.E),
            pady=(0, 15),
            padx=(15, 10),
        )

        self.browse_button = ttk.Button(
            main_frame, text="📁 Examinar", command=self.browse_folder
        )
        self.browse_button.grid(row=row, column=2, sticky=tk.W, pady=(0, 15))
        row += 1

        format_label = ttk.Label(
            main_frame, text="Formato:", font=("Arial", 12, "bold")
        )
        format_label.grid(row=row, column=0, sticky=tk.W, pady=(0, 20))

        self.format_var = tk.StringVar(value="wav")
        format_combo = ttk.Combobox(
            main_frame,
            textvariable=self.format_var,
            values=["wav", "mp3", "m4a", "flac"],
            state="readonly",
            width=15,
            font=("Arial", 11),
        )
        format_combo.grid(row=row, column=1, sticky=tk.W, pady=(0, 20), padx=(15, 0))
        row += 1

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=row, column=0, columnspan=3, pady=(20, 30))

        self.download_button = ttk.Button(
            button_frame,
            text="🎵 DESCARGAR AUDIO 🎵",
            command=self.download_audio,
            width=30,
        )
        self.download_button.pack(pady=(0, 15))

        style = ttk.Style()
        style.configure("Big.TButton", font=("Arial", 14, "bold"))
        self.download_button.configure(style="Big.TButton")

        self.get_info_button = ttk.Button(
            button_frame,
            text="📋 Ver Info del Video",
            command=self.get_video_info,
            width=20,
        )
        self.get_info_button.pack()
        row += 1

        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(
            row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(20, 0)
        )
        progress_frame.columnconfigure(0, weight=1)

        self.progress = ttk.Progressbar(progress_frame, mode="indeterminate", length=500)
        self.progress.grid(row=0, column=0, sticky=(tk.W, tk.E))

        self.status_label = ttk.Label(
            progress_frame, text="✅ Listo para descargar", font=("Arial", 11)
        )
        self.status_label.grid(row=1, column=0, pady=(10, 0))
        row += 1

        info_frame = ttk.LabelFrame(main_frame, text="📺 Información del Video", padding="15")
        info_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(30, 0))
        info_frame.columnconfigure(0, weight=1)

        self.info_text = tk.Text(
            info_frame, height=4, wrap=tk.WORD, bg="#ffffff", font=("Arial", 10)
        )
        info_scrollbar = ttk.Scrollbar(
            info_frame, orient=tk.VERTICAL, command=self.info_text.yview
        )
        self.info_text.configure(yscrollcommand=info_scrollbar.set)

        self.info_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        info_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        default_folder = os.path.join(
            os.path.expanduser("~"), "Downloads", "YouTube_Audio"
        )
        self.output_folder.set(default_folder)

    # --- 🔹 Clipboard watcher ---
    def check_clipboard(self):
        try:
            content = self.root.clipboard_get()
            if content != self.last_clipboard and self.validate_youtube_url(content):
                clean_url = self.clean_youtube_url(content)
                self.url.set(clean_url)
                self.last_clipboard = content
        except tk.TclError:
            pass

        # revisa cada 2 segundos
        self.root.after(2000, self.check_clipboard)

    def browse_folder(self):
        folder = filedialog.askdirectory(title="Seleccionar carpeta de destino")
        if folder:
            self.output_folder.set(folder)

    def validate_youtube_url(self, url):
        youtube_regex = re.compile(
            r"(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/"
            r"(watch\?v=|embed/|v/|.+\?v=)?([^&=%\?]{11})"
        )
        return youtube_regex.match(url)

    def clean_youtube_url(self, url):
        match = self.validate_youtube_url(url)
        if not match:
            return url
        video_id = match.group(6)
        return f"https://www.youtube.com/watch?v={video_id}"

    # --- 🔹 Obtener información del video ---
    def get_video_info(self):
        url = self.url.get().strip()
        if not self.validate_youtube_url(url):
            messagebox.showerror("Error", "❌ URL inválida")
            return

        def worker():
            self.progress.start()
            self.status_label.config(text="📋 Obteniendo info...")
            try:
                ydl_opts = {"quiet": True, "skip_download": True}
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=False)
                title = info.get("title", "Sin título")
                uploader = info.get("uploader", "Desconocido")
                duration = info.get("duration", 0)
                duration_min = duration // 60
                duration_sec = duration % 60

                text = f"Título: {title}\nCanal: {uploader}\nDuración: {duration_min}:{duration_sec:02d}"
                self.info_text.delete("1.0", tk.END)
                self.info_text.insert(tk.END, text)
                self.status_label.config(text="✅ Info obtenida")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.config(text="❌ Error al obtener info")
            finally:
                self.progress.stop()

        threading.Thread(target=worker, daemon=True).start()

       # --- 🔹 Descargar audio ---
    def download_audio(self):
        url = self.url.get().strip()
        folder = self.output_folder.get().strip()
        fmt = self.format_var.get()

        if not self.validate_youtube_url(url):
            messagebox.showerror("Error", "❌ URL inválida")
            return
        if not os.path.exists(folder):
            os.makedirs(folder)

        def worker():
            self.progress.start()
            self.status_label.config(text="⬇️ Descargando...")

            ydl_opts = {
                "format": "bestaudio/best",
                "outtmpl": os.path.join(folder, "%(title)s.%(ext)s"),
                "postprocessors": [
                    {
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": fmt,
                        "preferredquality": "192",
                    }
                ],
                "quiet": True,
            }

            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([url])
                self.status_label.config(text="✅ Descarga completa")
                messagebox.showinfo("Éxito", "Descarga completada correctamente")

                # --- 🔹 Abrir carpeta automáticamente al finalizar
                if sys.platform.startswith("win"):
                    os.startfile(folder)
                elif sys.platform.startswith("darwin"):  # macOS
                    subprocess.run(["open", folder])
                else:  # Linux
                    subprocess.run(["xdg-open", folder])

            except Exception as e:
                self.status_label.config(text="❌ Error en la descarga")
                messagebox.showerror("Error", str(e))
            finally:
                self.progress.stop()

        threading.Thread(target=worker, daemon=True).start()


def main():
    print("=" * 50)
    print("🎵 YOUTUBE AUDIO DOWNLOADER")
    print("=" * 50)

    try:
        import yt_dlp
        print(f"✅ yt-dlp versión: {yt_dlp.version.__version__}")
    except ImportError:
        print("❌ yt-dlp no instalado")
        print("💡 Ejecuta: pip install yt-dlp")
        input("Presiona Enter para salir...")
        return

    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True, check=True)
        print("✅ FFmpeg disponible")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  FFmpeg no encontrado")
        print("💡 Instala: winget install FFmpeg")

    print("🚀 Iniciando aplicación...")
    print("-" * 50)

    root = tk.Tk()
    app = YouTubeAudioDownloaderSimple(root)
    root.mainloop()


if __name__ == "__main__":
    main()

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.utils import platform
import yt_dlp
import threading
import os

# Solicitud de permisos básica para Android
if platform == 'android':
    from android.permissions import request_permissions, Permission
    request_permissions([Permission.READ_EXTERNAL_STORAGE, Permission.WRITE_EXTERNAL_STORAGE])

class YTDownloader(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        self.lbl_title = Label(text="Descargador MP3/M4A", font_size='24sp', size_hint=(1, 0.2))
        self.layout.add_widget(self.lbl_title)

        self.txt_url = TextInput(hint_text="Pega el enlace de YouTube aquí", multiline=False, size_hint=(1, 0.2))
        self.layout.add_widget(self.txt_url)

        self.btn_download = Button(text="DESCARGAR", background_color=(0, 0.8, 0, 1), size_hint=(1, 0.2))
        self.btn_download.bind(on_press=self.start_download)
        self.layout.add_widget(self.btn_download)

        self.lbl_status = Label(text="Listo para descargar", size_hint=(1, 0.2))
        self.layout.add_widget(self.lbl_status)

        return self.layout

    def start_download(self, instance):
        url = self.txt_url.text
        if not url:
            self.lbl_status.text = "❌ Pega un enlace primero"
            return

        self.btn_download.disabled = True
        self.lbl_status.text = "⏳ Procesando..."
        threading.Thread(target=self.download_logic, args=(url,)).start()

    def download_logic(self, url):
        # Ruta estandar de descargas en Android
        save_path = '/storage/emulated/0/Download/%(title)s.%(ext)s'

        ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio/best', # Prioriza m4a (compatible nativo Android)
            'outtmpl': save_path,
            'noplaylist': True,
            'ignoreerrors': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.update_label("✅ ¡Descargado en Downloads!")
        except Exception as e:
            self.update_label(f"❌ Error: {str(e)[:20]}...")

    def update_label(self, text):
        self.lbl_status.text = text
        self.btn_download.disabled = False
        self.txt_url.text = ""

if __name__ == '__main__':
    YTDownloader().run()
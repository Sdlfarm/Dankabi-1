import os
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserIconView

from security import VaultSecurity
from database import VaultDB

vault_sec = None
db = VaultDB()

# Tabbtar da cewa akwai folda ta sirri na adana fayiloli
MEDIA_DIR = "vault_media"
if not os.path.exists(MEDIA_DIR):
    os.makedirs(MEDIA_DIR)

class PinScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        
        title = Label(text="DANKABI GROUP\nVault Security", font_size='26sp', halign='center', bold=True)
        self.pin_input = TextInput(hint_text="Shigar da PIN (default: 1234)", password=True, multiline=False, input_filter='int', halign='center', font_size='20sp')
        btn_login = Button(text="BUƊE APP", size_hint=(1, 0.3), background_color=(0.1, 0.6, 0.2, 1))
        btn_login.bind(on_press=self.verify_pin)
        
        layout.add_widget(title)
        layout.add_widget(self.pin_input)
        layout.add_widget(btn_login)
        self.add_widget(layout)

    def verify_pin(self, instance):
        global vault_sec
        pin = self.pin_input.text
        if pin == "1234":
            vault_sec = VaultSecurity(pin)
            self.manager.current = 'dashboard'
            self.pin_input.text = ""
        else:
            popup = Popup(title='Kuskure!', content=Label(text='PIN din da ka sa ba daidai ba ne!'), size_hint=(0.8, 0.4))
            popup.open()

class DashboardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        layout.add_widget(Label(text="DANKABI VAULT - DASHBOARD", font_size='20sp', bold=True))
        
        btn_photos = Button(text="📷 Hotuna (Encrypted Photos)")
        btn_videos = Button(text="🎥 Bidiyoyi (Encrypted Videos)")
        btn_notes = Button(text="📝 Rubutun Sirri (Encrypted Notes)")
        btn_audio = Button(text="🎙️ Saututtuka & Audio Recorder")
        
        btn_notes.bind(on_press=lambda x: self.change_screen('notes'))
        btn_photos.bind(on_press=lambda x: self.change_screen('media', 'photo'))
        btn_videos.bind(on_press=lambda x: self.change_screen('media', 'video'))
        btn_audio.bind(on_press=lambda x: self.change_screen('media', 'audio'))
        
        layout.add_widget(btn_photos)
        layout.add_widget(btn_videos)
        layout.add_widget(btn_notes)
        layout.add_widget(btn_audio)
        
        btn_lock = Button(text="🔒 Kulle App", background_color=(0.8, 0.2, 0.2, 1))
        btn_lock.bind(on_press=self.lock_app)
        layout.add_widget(btn_lock)
        
        self.add_widget(layout)

    def change_screen(self, screen_name, media_type=None):
        if media_type:
            self.manager.get_screen('media').current_type = media_type
        self.manager.current = screen_name

    def lock_app(self, instance):
        global vault_sec
        vault_sec = None
        self.manager.current = 'pin'

class NotesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        
        layout.add_widget(Label(text="📝 DANKABI NOTES (ENCRYPTED)", font_size='18sp', bold=True))
        self.title_input = TextInput(hint_text="Kan Magana (Title)", multiline=False, size_hint_y=None, height=40)
        self.content_input = TextInput(hint_text="Rubuta saƙon sirri a nan...", multiline=True)
        
        btn_save = Button(text="💾 Adana Rubutu", size_hint_y=None, height=45, background_color=(0.1, 0.6, 0.2, 1))
        btn_save.bind(on_press=self.save_note)
        
        btn_back = Button(text="⬅️ Komawa Dashboard", size_hint_y=None, height=40)
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'dashboard'))
        
        layout.add_widget(self.title_input)
        layout.add_widget(self.content_input)
        layout.add_widget(btn_save)
        
        self.notes_list = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.notes_list.bind(minimum_height=self.notes_list.setter('height'))
        scroll = ScrollView()
        scroll.add_widget(self.notes_list)
        layout.add_widget(scroll)
        layout.add_widget(btn_back)
        self.add_widget(layout)

    def on_enter(self):
        self.load_notes()

    def save_note(self, instance):
        title = self.title_input.text
        content = self.content_input.text
        if title and content and vault_sec:
            encrypted_content = vault_sec.encrypt_bytes(content.encode('utf-8'))
            db.add_note(title, encrypted_content)
            self.title_input.text = ""
            self.content_input.text = ""
            self.load_notes()
            Popup(title='Nasarar Adanawa', content=Label(text='An garkame saƙon sirrinka lami lafiya!'), size_hint=(0.8, 0.4)).open()

    def load_notes(self):
        self.notes_list.clear_widgets()
        for note_id, title, encrypted_content in db.get_all_notes():
            decrypted = vault_sec.decrypt_bytes(encrypted_content) if vault_sec else None
            text_show = decrypted.decode('utf-8') if decrypted else "⚠️ Ba za ka iya buɗewa ba"
            btn = Button(text=f"📌 {title}:\n{text_show[:30]}...", size_hint_y=None, height=60)
            self.notes_list.add_widget(btn)

class MediaScreen(Screen):
    current_type = 'photo'

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        self.add_widget(self.layout)

    def on_enter(self):
        self.layout.clear_widgets()
        title_text = f"🔐 MEDIA VAULT ({self.current_type.upper()})"
        self.layout.add_widget(Label(text=title_text, font_size='18sp', bold=True))

        btn_add = Button(text=f"➕ Zaɓi {self.current_type} Don Ɓoyewa", size_hint_y=None, height=45, background_color=(0.1, 0.6, 0.2, 1))
        btn_add.bind(on_press=self.open_file_chooser)
        self.layout.add_widget(btn_add)

        self.media_list = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.media_list.bind(minimum_height=self.media_list.setter('height'))
        scroll = ScrollView()
        scroll.add_widget(self.media_list)
        self.layout.add_widget(scroll)

        btn_back = Button(text="⬅️ Komawa Dashboard", size_hint_y=None, height=40)
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'dashboard'))
        self.layout.add_widget(btn_back)

        self.load_media()

    def open_file_chooser(self, instance):
        content = BoxLayout(orientation='vertical')
        filechooser = FileChooserIconView()
        content.add_widget(filechooser)
        
        btn_select = Button(text="🔒 Garkame Wannan Fayil", size_hint_y=None, height=40)
        content.add_widget(btn_select)
        
        popup = Popup(title="Zaɓi Fayil", content=content, size_hint=(0.9, 0.9))
        
        def select_file(inst):
            if filechooser.selection:
                filepath = filechooser.selection[0]
                self.encrypt_and_save_file(filepath)
                popup.dismiss()
                
        btn_select.bind(on_press=select_file)
        popup.open()

    def encrypt_and_save_file(self, original_path):
        if not vault_sec:
            return
        
        filename = os.path.basename(original_path)
        with open(original_path, 'rb') as f:
            raw_data = f.read()
            
        encrypted_data = vault_sec.encrypt_bytes(raw_data)
        save_path = os.path.join(MEDIA_DIR, f"{filename}.enc")
        
        with open(save_path, 'wb') as f:
            f.write(encrypted_data)
            
        db.add_media(filename, self.current_type, save_path)
        self.load_media()
        Popup(title='Nasarar Ɓoyewa', content=Label(text=f'An garkame {filename} lami lafiya!'), size_hint=(0.8, 0.4)).open()

    def load_media(self):
        self.media_list.clear_widgets()
        for media_id, file_name, enc_path in db.get_media_by_type(self.current_type):
            btn = Button(text=f"🔒 {file_name} (Encrypted)", size_hint_y=None, height=50)
            self.media_list.add_widget(btn)

class DankabiVaultApp(App):
    def build(self):
        self.title = "Dankabi Group Vault"
        sm = ScreenManager()
        sm.add_widget(PinScreen(name='pin'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(NotesScreen(name='notes'))
        sm.add_widget(MediaScreen(name='media'))
        return sm

if __name__ == "__main__":
    DankabiVaultApp().run()
         

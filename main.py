     from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from security import VaultSecurity

# Global variable don riƙe garkuwar tsaro idan an buɗe app
vault_sec = None

# 1. Shafin Shigar da PIN Code (Lock Screen)
class PinScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        
        title = Label(
            text="DANKABI GROUP\nVault Security", 
            font_size='26sp', 
            halign='center',
            bold=True
        )
        
        self.pin_input = TextInput(
            hint_text="Shigar da PIN (default: 1234)", 
            password=True, 
            multiline=False,
            input_filter='int',
            halign='center',
            font_size='20sp'
        )
        
        btn_login = Button(
            text="BUƊE APP", 
            size_hint=(1, 0.3),
            background_color=(0.1, 0.6, 0.2, 1)
        )
        btn_login.bind(on_press=self.verify_pin)
        
        layout.add_widget(title)
        layout.add_widget(self.pin_input)
        layout.add_widget(btn_login)
        self.add_widget(layout)

    def verify_pin(self, instance):
        global vault_sec
        pin = self.pin_input.text
        
        # Saita PIN na gwaji
        if pin == "1234":
            # Kunna garkuwar AES Encryption da wannan PIN din
            vault_sec = VaultSecurity(pin)
            self.manager.current = 'dashboard'
            self.pin_input.text = ""
        else:
            popup = Popup(
                title='Kuskure!',
                content=Label(text='PIN din da ka sa ba daidai ba ne!'),
                size_hint=(0.8, 0.4)
            )
            popup.open()

# 2. Babban Shafin App (Dashboard)
class DashboardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        header = Label(text="DANKABI VAULT - DASHBOARD", font_size='20sp', bold=True)
        layout.add_widget(header)
        
        # Maɓallan Ayyuka
        btn_photos = Button(text="📷 Hotuna (Encrypted Photos)")
        btn_videos = Button(text="🎥 Bidiyoyi (Encrypted Videos)")
        btn_notes = Button(text="📝 Rubutun Sirri (Encrypted Notes)")
        btn_audio = Button(text="🎙️ Saututtuka & Audio Recorder")
        
        layout.add_widget(btn_photos)
        layout.add_widget(btn_videos)
        layout.add_widget(btn_notes)
        layout.add_widget(btn_audio)
        
        # Maɓallin Kulle App (Lock)
        btn_lock = Button(text="🔒 Kulle App", background_color=(0.8, 0.2, 0.2, 1))
        btn_lock.bind(on_press=self.lock_app)
        layout.add_widget(btn_lock)
        
        self.add_widget(layout)

    def lock_app(self, instance):
        global vault_sec
        vault_sec = None  # Cire garkuwa a kwakwalwar app din idan aka kulle
        self.manager.current = 'pin'

# App din gaba ɗaya
class DankabiVaultApp(App):
    def build(self):
        self.title = "Dankabi Group Vault"
        sm = ScreenManager()
        sm.add_widget(PinScreen(name='pin'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        return sm

if __name__ == "__main__":
    DankabiVaultApp().run()

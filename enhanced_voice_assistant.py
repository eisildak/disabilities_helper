import speech_recognition as sr
import pyttsx3
import re
import time

class VoiceCodeAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        
        # Türkçe ses ayarları
        self.setup_voice()
        
        # Kod parçacıkları - daha geniş koleksiyon
        self.code_snippets = {
            "print fonksiyonu": 'print("Merhaba Dünya")',
            "for döngüsü": 'for i in range(10):\n    print(i)',
            "while döngüsü": 'while koşul:\n    # kod',
            "if koşulu": 'if koşul:\n    # kod\nelse:\n    # kod',
            "fonksiyon tanımla": 'def fonksiyon_adı(parametre):\n    # kod\n    return sonuç',
            "liste oluştur": 'liste = [1, 2, 3, 4, 5]',
            "sözlük oluştur": 'sözlük = {"anahtar": "değer"}',
            "try except": 'try:\n    # denenmesi gereken kod\nexcept Exception as e:\n    print(f"Hata: {e}")',
            "sınıf tanımla": 'class SınıfAdı:\n    def __init__(self):\n        pass',
            "dosya oku": 'with open("dosya.txt", "r") as f:\n    içerik = f.read()',
            "dosya yaz": 'with open("dosya.txt", "w") as f:\n    f.write("metin")',
            "import etme": 'import modül_adı',
            "lambda fonksiyon": 'lambda x: x * 2',
            "list comprehension": '[x*2 for x in range(10)]'
        }
        
        # Mikrofon kalibrasyonu
        self.calibrate_microphone()
    
    def setup_voice(self):
        """Ses motorunu ayarla"""
        voices = self.engine.getProperty('voices')
        # Türkçe ses varsa kullan
        for voice in voices:
            if 'turkish' in voice.name.lower() or 'tr' in voice.id.lower():
                self.engine.setProperty('voice', voice.id)
                break
        
        # Konuşma hızını ayarla
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.8)
    
    def speak(self, text):
        """Metni sesli olarak söyle"""
        print(f"🔊 {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def calibrate_microphone(self):
        """Mikrofonu çevre sesine göre kalibre et"""
        print("🎤 Mikrofon kalibre ediliyor...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("✅ Mikrofon kalibrasyonu tamamlandı.")
    
    def listen_command(self, timeout=5):
        """Kullanıcıdan ses komutu al"""
        try:
            with self.microphone as source:
                print("🎯 Komutunuzu söyleyin... (5 saniye içinde)")
                # Daha kısa timeout ve daha az sessizlik süresi
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=3)
            
            print("🔄 Komut işleniyor...")
            # Google Speech Recognition ile Türkçe tanıma
            command = self.recognizer.recognize_google(audio, language="tr-TR")
            print(f"✅ Anlaşılan komut: '{command}'")
            return command.lower().strip()
            
        except sr.WaitTimeoutError:
            self.speak("Zaman aşımı. Lütfen tekrar deneyin.")
            return ""
        except sr.UnknownValueError:
            self.speak("Komutunuzu anlayamadım. Lütfen net bir şekilde tekrar söyleyin.")
            return ""
        except sr.RequestError as e:
            self.speak("İnternet bağlantısında sorun var.")
            print(f"Hata: {e}")
            return ""
    
    def find_best_match(self, command):
        """En uygun kod parçacığını bul"""
        command = command.lower()
        
        # Tam eşleşme kontrolü
        if command in self.code_snippets:
            return command
        
        # Kısmi eşleşme kontrolü
        for key in self.code_snippets.keys():
            if any(word in command for word in key.split()):
                return key
        
        # Anahtar kelime eşleştirme
        keyword_mapping = {
            'yazdır': 'print fonksiyonu',
            'ekrana': 'print fonksiyonu',
            'döngü': 'for döngüsü',
            'tekrar': 'for döngüsü',
            'koşul': 'if koşulu',
            'eğer': 'if koşulu',
            'fonksiyon': 'fonksiyon tanımla',
            'liste': 'liste oluştur',
            'sözlük': 'sözlük oluştur',
            'hata': 'try except',
            'sınıf': 'sınıf tanımla',
            'class': 'sınıf tanımla',
            'oku': 'dosya oku',
            'yaz': 'dosya yaz'
        }
        
        for keyword, snippet_key in keyword_mapping.items():
            if keyword in command:
                return snippet_key
        
        return None
    
    def execute_command(self, command):
        """Komutu çalıştır ve kod parçacığını göster"""
        if not command:
            return
        
        # Özel komutlar
        if 'çıkış' in command or 'kapat' in command or 'bitir' in command:
            self.speak("Program kapatılıyor. İyi günler!")
            return False
        
        if 'yardım' in command or 'komut' in command:
            self.show_available_commands()
            return True
        
        if 'temizle' in command:
            print("\n" * 50)  # Ekranı temizle
            self.speak("Ekran temizlendi.")
            return True
        
        # Kod parçacığı arama
        best_match = self.find_best_match(command)
        
        if best_match:
            code = self.code_snippets[best_match]
            print(f"\n📝 Kod Parçacığı ({best_match}):")
            print("=" * 50)
            print(code)
            print("=" * 50)
            self.speak(f"{best_match} kod parçacığı eklendi.")
        else:
            available_commands = list(self.code_snippets.keys())[:3]
            self.speak("Bu komut için kod parçacığı bulunamadı. Mevcut komutlardan bazıları: " + ", ".join(available_commands))
        
        return True
    
    def show_available_commands(self):
        """Mevcut komutları göster"""
        print("\n📋 Mevcut Komutlar:")
        print("=" * 50)
        for i, command in enumerate(self.code_snippets.keys(), 1):
            print(f"{i:2d}. {command}")
        print("=" * 50)
        print("🔹 Özel Komutlar: 'yardım', 'temizle', 'çıkış'")
        self.speak("Mevcut komutlar ekranda gösteriliyor.")
    
    def run(self):
        """Ana program döngüsü"""
        print("🚀 Sesli Kod Yazma Asistanı")
        print("=" * 50)
        self.speak("Sesli kod yazma asistanınız aktif. Yardım için 'yardım' deyin.")
        
        error_count = 0
        max_errors = 3
        
        while True:
            try:
                command = self.listen_command()
                
                if not command:
                    error_count += 1
                    if error_count >= max_errors:
                        self.speak("Çok fazla hata oluştu. Program kapatılıyor.")
                        break
                    continue
                
                error_count = 0  # Başarılı komut sonrası hata sayacını sıfırla
                
                if not self.execute_command(command):
                    break
                
                time.sleep(0.5)  # Kısa bekleme
                
            except KeyboardInterrupt:
                self.speak("Program kullanıcı tarafından durduruldu.")
                break
            except Exception as e:
                print(f"Beklenmeyen hata: {e}")
                self.speak("Beklenmeyen bir hata oluştu.")
                error_count += 1
                if error_count >= max_errors:
                    break

def main():
    assistant = VoiceCodeAssistant()
    assistant.run()

if __name__ == "__main__":
    main()
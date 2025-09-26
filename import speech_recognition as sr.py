import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    
    # Mikrofon ayarları - daha iyi tanıma için
    with sr.Microphone() as source:
        print("🎤 Dinleniyor... Komutunuzu net bir şekilde söyleyin:")
        print("💡 Örnek: 'yazdır', 'for döngüsü', 'liste oluştur'")
        
        # Çevresel gürültüyü ayarla
        r.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            # 5 saniye bekle, 3 saniye sessizlikte dur
            audio = r.listen(source, timeout=5, phrase_time_limit=3)
        except sr.WaitTimeoutError:
            speak("Zaman aşımı. Tekrar deneyin.")
            return ""
    
    try:
        print("🔄 Komut işleniyor...")
        command = r.recognize_google(audio, language="tr-TR")
        print(f"✅ Anlaşılan: '{command}'")
        return command.lower()
        
    except sr.UnknownValueError:
        speak("Komutunuzu anlayamadım. Lütfen daha net konuşun.")
        print("❌ Ses tanınamadı")
        return ""
        
    except sr.RequestError:
        speak("İnternet bağlantısı gerekli. Lütfen bağlantınızı kontrol edin.")
        print("❌ İnternet bağlantısı hatası")
        return ""

def execute_command(command):
    # Genişletilmiş Türkçe kod parçacıkları
    code_snippets = {
        # Temel komutlar
        "yazdır": 'print("Merhaba Dünya")',
        "print fonksiyonu": 'print("Merhaba Dünya")',
        "ekrana yazdır": 'print("Metin buraya")',
        
        # Döngüler
        "for döngüsü": 'for i in range(10):\n    print(i)',
        "while döngüsü": 'while koşul:\n    print("Çalışıyor")\n    # koşul güncelle',
        "döngü yap": 'for öğe in liste:\n    print(öğe)',
        
        # Koşullar
        "if koşulu": 'if koşul:\n    print("Doğru")\nelse:\n    print("Yanlış")',
        "eğer koşulu": 'if x > 0:\n    print("Pozitif")\nelif x < 0:\n    print("Negatif")\nelse:\n    print("Sıfır")',
        
        # Fonksiyonlar
        "fonksiyon tanımla": 'def fonksiyon_adı(parametre):\n    """Fonksiyon açıklaması"""\n    sonuç = parametre * 2\n    return sonuç',
        "fonksiyon yap": 'def hesapla(sayı1, sayı2):\n    return sayı1 + sayı2',
        
        # Veri yapıları
        "liste oluştur": 'liste = ["elma", "armut", "muz"]',
        "liste yap": 'sayılar = [1, 2, 3, 4, 5]',
        "sözlük oluştur": 'kişi = {"ad": "Ali", "yaş": 25, "şehir": "İstanbul"}',
        "sözlük yap": 'notlar = {"matematik": 85, "fizik": 90, "kimya": 78}',
        
        # Hata yönetimi
        "try except": 'try:\n    sayı = int(input("Bir sayı girin: "))\n    sonuç = 10 / sayı\n    print(f"Sonuç: {sonuç}")\nexcept ValueError:\n    print("Geçersiz sayı!")\nexcept ZeroDivisionError:\n    print("Sıfıra bölme hatası!")',
        "hata yakala": 'try:\n    # riskli kod\n    pass\nexcept Exception as hata:\n    print(f"Hata oluştu: {hata}")',
        
        # Sınıflar
        "sınıf tanımla": 'class Kişi:\n    def __init__(self, ad, yaş):\n        self.ad = ad\n        self.yaş = yaş\n    \n    def bilgi_ver(self):\n        return f"Ad: {self.ad}, Yaş: {self.yaş}"',
        "class yap": 'class Araba:\n    def __init__(self, marka, model):\n        self.marka = marka\n        self.model = model',
        
        # Dosya işlemleri
        "dosya oku": 'with open("dosya.txt", "r", encoding="utf-8") as dosya:\n    içerik = dosya.read()\n    print(içerik)',
        "dosya yaz": 'with open("çıktı.txt", "w", encoding="utf-8") as dosya:\n    dosya.write("Merhaba Dünya!")',
        "dosya işlemi": 'import os\nif os.path.exists("dosya.txt"):\n    with open("dosya.txt", "r") as f:\n        veri = f.read()',
        
        # Import işlemleri
        "kütüphane ekle": 'import matematik\nfrom datetime import datetime\nimport random',
        "import et": 'import numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt',
        
        # Matematiksel işlemler
        "matematik": 'import math\nsonuç = math.sqrt(16)\nprint(f"Karekök: {sonuç}")',
        "hesaplama": 'toplam = sum([1, 2, 3, 4, 5])\nortalama = toplam / 5\nprint(f"Ortalama: {ortalama}")',
        
        # Web işlemleri
        "web isteği": 'import requests\nyanıt = requests.get("https://api.example.com")\nveri = yanıt.json()',
        
        # Zamanlama
        "tarih saat": 'from datetime import datetime\nşimdi = datetime.now()\nprint(f"Şu anki zaman: {şimdi}")'
    }
    
    # Komut normalleştirme - Türkçe karakterleri ve boşlukları temizle
    normalized_command = command.lower().strip()
    
    # Önce tam eşleşme ara
    if normalized_command in code_snippets:
        print(f"\n--- {normalized_command.title()} ---")
        print(code_snippets[normalized_command])
        speak("Kod parçacığı hazırlandı.")
        return
    
    # Kısmi eşleşme ara
    for anahtar in code_snippets.keys():
        if any(kelime in normalized_command for kelime in anahtar.split()):
            print(f"\n--- {anahtar.title()} ---")
            print(code_snippets[anahtar])
            speak(f"{anahtar} kod parçacığı bulundu.")
            return
    
    # Anahtar kelime eşleştirme
    anahtar_kelimeler = {
        "yazdır": "yazdır",
        "ekrana": "ekrana yazdır", 
        "döngü": "for döngüsü",
        "tekrar": "döngü yap",
        "koşul": "if koşulu",
        "eğer": "eğer koşulu",
        "fonksiyon": "fonksiyon tanımla",
        "liste": "liste oluştur",
        "sözlük": "sözlük oluştur",
        "hata": "hata yakala",
        "sınıf": "sınıf tanımla",
        "dosya": "dosya oku",
        "matematik": "matematik",
        "hesap": "hesaplama",
        "tarih": "tarih saat",
        "web": "web isteği"
    }
    
    for kelime, komut in anahtar_kelimeler.items():
        if kelime in normalized_command:
            if komut in code_snippets:
                print(f"\n--- {komut.title()} ---")
                print(code_snippets[komut])
                speak(f"{komut} ile eşleşen kod bulundu.")
                return
    
    # Komut bulunamadı
    speak("Bu komut için kod parçacığı bulunamadı. Mevcut komutlar: yazdır, döngü, koşul, fonksiyon, liste, sözlük.")

def main():
    print("🎤 Türkçe Sesli Kod Yazma Asistanı")
    print("=" * 50)
    print("📝 Kullanabileceğiniz komutlar:")
    print("• yazdır / ekrana yazdır")
    print("• döngü / for döngüsü / while döngüsü") 
    print("• koşul / eğer koşulu")
    print("• fonksiyon tanımla / fonksiyon yap")
    print("• liste oluştur / sözlük oluştur")
    print("• hata yakala / try except")
    print("• sınıf tanımla / class yap")
    print("• dosya oku / dosya yaz")
    print("• matematik / hesaplama")
    print("• tarih saat / web isteği")
    print("• 'çıkış' - programdan çıkmak için")
    print("=" * 50)
    
    speak("Türkçe sesli kod yazma asistanınız hazır. Komutlarınızı söyleyebilirsiniz.")
    
    komut_sayısı = 0
    
    while True:
        try:
            command = listen_command()
            
            if not command:
                continue
                
            # Çıkış komutları
            if any(kelime in command for kelime in ["çıkış", "kapat", "bitir", "dur", "tamam"]):
                speak("Program kapatılıyor. İyi günler!")
                break
            
            # Yardım komutu
            if "yardım" in command or "komut" in command:
                speak("Mevcut komutlar: yazdır, döngü, koşul, fonksiyon, liste, sözlük, hata yakala, sınıf tanımla, dosya işlemleri.")
                continue
                
            komut_sayısı += 1
            print(f"\n🔹 Komut #{komut_sayısı}: {command}")
            execute_command(command)
            
        except KeyboardInterrupt:
            speak("Program durduruldu.")
            break
        except Exception as e:
            print(f"Hata: {e}")
            speak("Bir hata oluştu, devam ediliyor.")

if __name__ == "__main__":
    main()
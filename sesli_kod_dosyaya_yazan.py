import speech_recognition as sr
import pyttsx3
import datetime
import os
import time

class SesliKodYazici:
    def __init__(self):
        self.output_file = "üretilen_kodlar.py"
        self.session_file = f"kod_oturumu_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.py"
        
        # İlk dosya başlığını oluştur
        self.initialize_output_file()
    
    def initialize_output_file(self):
        """Çıktı dosyasını başlat"""
        header = f'''# Sesli Kod Asistanı - Üretilen Kodlar
# Oluşturulma Tarihi: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
# Bu dosya sesli komutlarla otomatik olarak oluşturulmuştur.

"""
Sesli Kod Asistanı Oturumu
Komutlarınız bu dosyaya otomatik olarak kaydedilecek.
"""

'''
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write(header)
        
        with open(self.session_file, 'w', encoding='utf-8') as f:
            f.write(header)
        
        print(f"📁 Kodlar şu dosyalara kaydedilecek:")
        print(f"   • Ana dosya: {self.output_file}")
        print(f"   • Bu oturum: {self.session_file}")

def speak(text):
    engine = pyttsx3.init()
    
    # Türkçe ses ayarları
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'turkish' in voice.name.lower() or 'tr' in voice.id.lower():
            engine.setProperty('voice', voice.id)
            break
    
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 0.8)
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("🎤 Dinleniyor... Komutunuzu net bir şekilde söyleyin:")
        print("💡 Örnek: 'yazdır', 'for döngüsü', 'liste oluştur'")
        
        r.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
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
        return ""
        
    except sr.RequestError:
        speak("İnternet bağlantısı gerekli. Lütfen bağlantınızı kontrol edin.")
        return ""

def save_code_to_files(kod_yazici, komut, kod, açıklama=""):
    """Kodu hem ana dosyaya hem de oturum dosyasına kaydet ve sesli olarak oku"""
    timestamp = datetime.datetime.now().strftime('%H:%M:%S')
    
    # Kod bloğunu formatla
    kod_blogu = f'''
# --- {komut.title()} ---
# Komut zamanı: {timestamp}
{f"# {açıklama}" if açıklama else ""}

{kod}

# {"-" * 50}
'''
    
    try:
        # Ana dosyaya ekle
        with open(kod_yazici.output_file, 'a', encoding='utf-8') as f:
            f.write(kod_blogu)
        
        # Oturum dosyasına ekle
        with open(kod_yazici.session_file, 'a', encoding='utf-8') as f:
            f.write(kod_blogu)
        
        print(f"💾 Kod dosyalara kaydedildi!")
        
        # Kodu sesli olarak oku
        speak_code(komut, kod, açıklama)
        
        return True
        
    except Exception as e:
        print(f"❌ Dosya kaydetme hatası: {e}")
        return False

def speak_code(komut, kod, açıklama=""):
    """Yazılan kodu sesli olarak oku"""
    try:
        # Açıklama varsa onu oku
        if açıklama:
            speak(f"{komut} komutu oluşturuldu. {açıklama}")
        else:
            speak(f"{komut} komutu oluşturuldu.")
        
        # Kodu satır satır sesli olarak oku
        kod_satırları = kod.split('\n')
        temizlenmiş_satırlar = []
        
        for satır in kod_satırları[:5]:  # İlk 5 satırı oku
            satır = satır.strip()
            if satır and not satır.startswith('#'):
                # Python anahtar kelimelerini Türkçe olarak oku
                türkçe_kod = translate_python_to_turkish(satır)
                temizlenmiş_satırlar.append(türkçe_kod)
        
        if temizlenmiş_satırlar:
            speak("Yazılan kod şu şekilde:")
            for satır in temizlenmiş_satırlar:
                speak(satır)
                
        speak("Kod başarıyla oluşturuldu ve kaydedildi.")
            
    except Exception as e:
        print(f"❌ Sesli okuma hatası: {e}")

def translate_python_to_turkish(kod_satırı):
    """Python kodunu Türkçe açıklamasına çevir"""
    # Temel Python anahtar kelimelerini Türkçe'ye çevir
    çeviriler = {
        'print(': 'ekrana yazdır ',
        'for': 'her',
        'in range(': 'aralığında ',
        'while': 'koşulu sağlandığı sürece',
        'if': 'eğer',
        'else:': 'yoksa',
        'def': 'fonksiyon tanımla',
        'return': 'geri döndür',
        'class': 'sınıf tanımla',
        '=': 'eşittir',
        '==': 'eşit mi',
        '!=': 'eşit değil mi',
        'True': 'doğru',
        'False': 'yanlış',
        'and': 've',
        'or': 'veya',
        'not': 'değil'
    }
    
    türkçe_satır = kod_satırı
    for ing, tr in çeviriler.items():
        türkçe_satır = türkçe_satır.replace(ing, tr)
    
    return türkçe_satır

def execute_command(kod_yazici, command):
    # Genişletilmiş Türkçe kod parçacıkları
    code_snippets = {
        # Temel komutlar
        "yazdır": {
            'kod': 'print("Merhaba Dünya!")',
            'açıklama': 'Temel print fonksiyonu'
        },
        "print fonksiyonu": {
            'kod': 'print("İstediğiniz metni buraya yazın")',
            'açıklama': 'Print fonksiyonu ile metin yazdırma'
        },
        "ekrana yazdır": {
            'kod': 'metin = "Ekrana yazdırılacak metin"\nprint(metin)',
            'açıklama': 'Değişken kullanarak ekrana yazdırma'
        },
        
        # Döngüler
        "for döngüsü": {
            'kod': 'for i in range(10):\n    print(f"Sayı: {i}")',
            'açıklama': '0-9 arası sayıları yazdıran for döngüsü'
        },
        "while döngüsü": {
            'kod': 'sayaç = 0\nwhile sayaç < 5:\n    print(f"Döngü: {sayaç}")\n    sayaç += 1',
            'açıklama': 'Koşullu while döngüsü'
        },
        "döngü yap": {
            'kod': 'listе = ["elma", "armut", "muz"]\nfor meyve in liste:\n    print(f"Meyve: {meyve}")',
            'açıklama': 'Liste elemanları üzerinde döngü'
        },
        
        # Koşullar  
        "if koşulu": {
            'kod': 'sayı = 10\nif sayı > 5:\n    print("Sayı 5\'ten büyük")\nelse:\n    print("Sayı 5\'ten küçük veya eşit")',
            'açıklama': 'Temel if-else koşulu'
        },
        "eğer koşulu": {
            'kod': 'yaş = 18\nif yaş >= 18:\n    print("Yetişkin")\nelif yaş >= 13:\n    print("Genç")\nelse:\n    print("Çocuk")',
            'açıklama': 'Çoklu koşul kontrolü ile yaş kategorisi'
        },
        
        # Fonksiyonlar
        "fonksiyon tanımla": {
            'kod': 'def selamla(isim):\n    """\n    Verilen isim ile selamlama yapar\n    """\n    return f"Merhaba {isim}!"\n\n# Fonksiyonu kullan\nsonuç = selamla("Ali")\nprint(sonuç)',
            'açıklama': 'Parametre alan ve değer döndüren fonksiyon'
        },
        "fonksiyon yap": {
            'kod': 'def hesapla(sayı1, sayı2, işlem="topla"):\n    if işlem == "topla":\n        return sayı1 + sayı2\n    elif işlem == "çıkar":\n        return sayı1 - sayı2\n    elif işlem == "çarp":\n        return sayı1 * sayı2\n    else:\n        return "Geçersiz işlem"\n\n# Fonksiyonu test et\nprint(hesapla(10, 5, "topla"))',
            'açıklama': 'Matematiksel işlemler yapan fonksiyon'
        },
        
        # Veri yapıları
        "liste oluştur": {
            'kod': 'meyveler = ["elma", "armut", "muz", "çilek"]\nprint("Meyveler:", meyveler)\nprint("İlk meyve:", meyveler[0])\nmeyveler.append("kivi")\nprint("Güncel liste:", meyveler)',
            'açıklama': 'Liste oluşturma ve temel liste işlemleri'
        },
        "sözlük oluştur": {
            'kod': 'kişi = {\n    "ad": "Ahmet",\n    "yaş": 25,\n    "şehir": "İstanbul",\n    "meslek": "Mühendis"\n}\n\nprint("Kişi bilgileri:", kişi)\nprint(f"Adı: {kişi[\'ad\']}, Yaşı: {kişi[\'yaş\']}")',
            'açıklama': 'Sözlük (dictionary) oluşturma ve kullanma'
        },
        
        # Hata yönetimi
        "hata yakala": {
            'kod': 'try:\n    sayı = int(input("Bir sayı girin: "))\n    sonuç = 100 / sayı\n    print(f"Sonuç: {sonuç}")\nexcept ValueError:\n    print("❌ Geçersiz sayı girdiniz!")\nexcept ZeroDivisionError:\n    print("❌ Sıfıra bölme hatası!")\nexcept Exception as hata:\n    print(f"❌ Beklenmeyen hata: {hata}")\nelse:\n    print("✅ İşlem başarılı!")\nfinally:\n    print("İşlem tamamlandı.")',
            'açıklama': 'Kapsamlı hata yakalama ve yönetimi'
        },
        
        # Sınıflar
        "sınıf tanımla": {
            'kod': 'class Araba:\n    def __init__(self, marka, model, yıl):\n        self.marka = marka\n        self.model = model\n        self.yıl = yıl\n        self.hız = 0\n    \n    def hızlan(self, artış):\n        self.hız += artış\n        print(f"{self.marka} {self.model} şimdi {self.hız} km/h hızla gidiyor")\n    \n    def bilgi_ver(self):\n        return f"{self.yıl} {self.marka} {self.model}"\n\n# Sınıfı kullan\narabam = Araba("Toyota", "Corolla", 2020)\nprint(arabam.bilgi_ver())\narabam.hızlan(50)',
            'açıklama': 'Araba sınıfı örneği ile OOP kavramları'
        },
        
        # Dosya işlemleri  
        "dosya oku": {
            'kod': 'dosya_adı = "örnek.txt"\n\ntry:\n    with open(dosya_adı, "r", encoding="utf-8") as dosya:\n        içerik = dosya.read()\n        print("📄 Dosya içeriği:")\n        print(içerik)\nexcept FileNotFoundError:\n    print(f"❌ {dosya_adı} dosyası bulunamadı!")\nexcept Exception as hata:\n    print(f"❌ Dosya okuma hatası: {hata}")',
            'açıklama': 'Güvenli dosya okuma işlemi'
        },
        "dosya yaz": {
            'kod': 'dosya_adı = "çıktı.txt"\nveri = "Bu metin dosyaya yazılacak!\\nİkinci satır burası."\n\ntry:\n    with open(dosya_adı, "w", encoding="utf-8") as dosya:\n        dosya.write(veri)\n    print(f"✅ {dosya_adı} dosyasına yazıldı!")\nexcept Exception as hata:\n    print(f"❌ Dosya yazma hatası: {hata}")',
            'açıklama': 'Dosyaya metin yazma işlemi'
        },
        
        # Matematik
        "matematik": {
            'kod': 'import math\n\nsayı = 16\nprint(f"Sayı: {sayı}")\nprint(f"Karekök: {math.sqrt(sayı)}")\nprint(f"Karesi: {sayı**2}")\nprint(f"Faktöriyel: {math.factorial(5)}")\nprint(f"Pi değeri: {math.pi:.4f}")\nprint(f"Sinüs(90°): {math.sin(math.radians(90))}")',
            'açıklama': 'Temel matematiksel işlemler'
        },
        
        # Web işlemleri
        "web isteği": {
            'kod': 'import requests\nimport json\n\ntry:\n    # Örnek API çağrısı\n    url = "https://httpbin.org/json"\n    yanıt = requests.get(url, timeout=5)\n    \n    if yanıt.status_code == 200:\n        veri = yanıt.json()\n        print("✅ Web isteği başarılı!")\n        print("📊 Alınan veri:", json.dumps(veri, indent=2))\n    else:\n        print(f"❌ HTTP Hatası: {yanıt.status_code}")\n        \nexcept requests.exceptions.Timeout:\n    print("❌ İstek zaman aşımına uğradı")\nexcept requests.exceptions.RequestException as hata:\n    print(f"❌ İstek hatası: {hata}")',
            'açıklama': 'HTTP web isteği ve JSON işleme'
        },
        
        # Tarih ve saat
        "tarih saat": {
            'kod': 'from datetime import datetime, timedelta\nimport time\n\n# Şu anki tarih ve saat\nşimdi = datetime.now()\nprint(f"📅 Şu anki tarih ve saat: {şimdi}")\nprint(f"📅 Formatlanmış: {şimdi.strftime(\'%d/%m/%Y %H:%M:%S\')}")\n\n# Tarih hesaplamaları\nyarın = şimdi + timedelta(days=1)\ngeçen_hafta = şimdi - timedelta(weeks=1)\n\nprint(f"📅 Yarın: {yarın.strftime(\'%d/%m/%Y\')}")\nprint(f"📅 Geçen hafta: {geçen_hafta.strftime(\'%d/%m/%Y\')}")',
            'açıklama': 'Tarih, saat işlemleri ve formatlama'
        }
    }
    
    # Komut normalleştirme
    normalized_command = command.lower().strip()
    
    # Önce tam eşleşme ara
    if normalized_command in code_snippets:
        snippet = code_snippets[normalized_command]
        print(f"\n📝 {normalized_command.title()}")
        print("=" * 50)
        print(snippet['kod'])
        print("=" * 50)
        
        # Dosyaya kaydet
        if save_code_to_files(kod_yazici, normalized_command, snippet['kod'], snippet['açıklama']):
            speak(f"{normalized_command} kodu hazırlandı ve dosyaya kaydedildi.")
        else:
            speak(f"{normalized_command} kodu hazırlandı ancak dosyaya kaydedilemedi.")
        return
    
    # Kısmi eşleşme ara
    for anahtar, snippet in code_snippets.items():
        if any(kelime in normalized_command for kelime in anahtar.split()):
            print(f"\n📝 {anahtar.title()}")
            print("=" * 50)
            print(snippet['kod'])
            print("=" * 50)
            
            # Dosyaya kaydet
            if save_code_to_files(kod_yazici, anahtar, snippet['kod'], snippet['açıklama']):
                speak(f"{anahtar} kodu bulundu ve dosyaya kaydedildi.")
            else:
                speak(f"{anahtar} kodu bulundu ancak dosyaya kaydedilemedi.")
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
        "web": "web isteği",
        "tarih": "tarih saat"
    }
    
    for kelime, komut in anahtar_kelimeler.items():
        if kelime in normalized_command and komut in code_snippets:
            snippet = code_snippets[komut]
            print(f"\n📝 {komut.title()}")
            print("=" * 50)
            print(snippet['kod'])
            print("=" * 50)
            
            # Dosyaya kaydet
            if save_code_to_files(kod_yazici, komut, snippet['kod'], snippet['açıklama']):
                speak(f"{komut} kodu eşleşti ve dosyaya kaydedildi.")
            else:
                speak(f"{komut} kodu eşleşti ancak dosyaya kaydedilemedi.")
            return
    
    # Komut bulunamadı
    speak("Bu komut için kod parçacığı bulunamadı. Mevcut komutlar: yazdır, döngü, koşul, fonksiyon, liste, sözlük.")

def show_file_content(kod_yazici):
    """Oluşturulan dosya içeriğini göster ve sesli olarak oku"""
    try:
        if os.path.exists(kod_yazici.output_file):
            with open(kod_yazici.output_file, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"\n📄 {kod_yazici.output_file} Dosya İçeriği:")
            print("=" * 60)
            print(content[-1000:])  # Son 1000 karakteri göster
            print("=" * 60)
            speak("Dosya içeriği ekranda gösteriliyor.")
            
            # Dosya içeriğini sesli olarak özetle
            kod_bloklarını_say = content.count('# ---')
            speak(f"Dosyanızda toplam {kod_bloklarını_say} kod bloğu bulunuyor.")
            
            # Son eklenen kodu sesli olarak oku
            if '# ---' in content:
                son_blok_başı = content.rfind('# ---')
                if son_blok_başı != -1:
                    son_blok = content[son_blok_başı:]
                    satırlar = son_blok.split('\n')[:10]  # İlk 10 satırı al
                    for satır in satırlar:
                        if satır.strip() and not satır.startswith('#') and not satır.startswith('-'):
                            türkçe_kod = translate_python_to_turkish(satır.strip())
                            speak(f"Son kod: {türkçe_kod}")
                            break
        else:
            print("❌ Dosya henüz oluşturulmamış.")
            speak("Henüz kod dosyası oluşturulmamış.")
    except Exception as e:
        print(f"❌ Dosya okuma hatası: {e}")
        speak("Dosya okuma sırasında hata oluştu.")

def read_last_code(kod_yazici):
    """Son yazılan kodu sesli olarak oku"""
    try:
        if os.path.exists(kod_yazici.output_file):
            with open(kod_yazici.output_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            if '# ---' in content:
                # Son kod bloğunu bul
                son_blok_başı = content.rfind('# ---')
                if son_blok_başı != -1:
                    son_blok = content[son_blok_başı:]
                    satırlar = son_blok.split('\n')
                    
                    # Komut adını bul
                    komut_adı = ""
                    for satır in satırlar:
                        if satır.startswith('# ---') and '---' in satır:
                            komut_adı = satır.replace('# ---', '').replace('---', '').strip()
                            break
                    
                    speak(f"Son yazılan kod: {komut_adı}")
                    
                    # Kodu sesli olarak oku
                    for satır in satırlar[1:10]:  # İlk satırı geç, sonrakilerden 9 tanesini al
                        satır = satır.strip()
                        if satır and not satır.startswith('#') and not satır.startswith('-'):
                            türkçe_kod = translate_python_to_turkish(satır)
                            speak(türkçe_kod)
                            time.sleep(0.5)  # Okunabilirlik için kısa bekleme
                else:
                    speak("Henüz kod yazılmamış.")
            else:
                speak("Dosyada kod bulunamadı.")
        else:
            speak("Kod dosyası henüz oluşturulmamış.")
    except Exception as e:
        print(f"❌ Kod okuma hatası: {e}")
        speak("Kod okuma sırasında hata oluştu.")

def main():
    # Kod yazıcı nesnesini oluştur
    kod_yazici = SesliKodYazici()
    
    print("🎤 Türkçe Sesli Kod Yazma Asistanı (Dosyaya Kayıt)")
    print("=" * 60)
    print("📝 Kullanabileceğiniz komutlar:")
    print("• yazdır / ekrana yazdır")
    print("• döngü / for döngüsü / while döngüsü") 
    print("• koşul / eğer koşulu")
    print("• fonksiyon tanımla / fonksiyon yap")
    print("• liste oluştur / sözlük oluştur")
    print("• hata yakala")
    print("• sınıf tanımla")
    print("• dosya oku / dosya yaz")
    print("• matematik / web isteği / tarih saat")
    print("• 'dosya göster' - oluşturulan kodu görmek için")
    print("• 'kodu oku' - son yazılan kodu sesli olarak duymak için")
    print("• 'çıkış' - programdan çıkmak için")
    print("=" * 60)
    
    speak("Türkçe sesli kod asistanınız hazır. Kodlarınız otomatik olarak dosyaya kaydedilecek.")
    
    komut_sayısı = 0
    
    while True:
        try:
            command = listen_command()
            
            if not command:
                continue
                
            # Çıkış komutları
            if any(kelime in command for kelime in ["çıkış", "kapat", "bitir", "dur"]):
                print(f"\n📊 Toplam {komut_sayısı} komut işlendi.")
                print(f"📁 Kodlarınız şu dosyalarda:")
                print(f"   • {kod_yazici.output_file}")
                print(f"   • {kod_yazici.session_file}")
                speak("Program kapatılıyor. Kodlarınız dosyalara kaydedildi. İyi günler!")
                break
            
            # Özel komutlar
            if "yardım" in command or "komutlar" in command:
                speak("Mevcut komutlar: yazdır, döngü, koşul, fonksiyon, liste, sözlük, hata yakala, matematik, web isteği.")
                continue
                
            if "dosya göster" in command or "dosya içeriği" in command:
                show_file_content(kod_yazici)
                continue
                
            if "kodu oku" in command or "son kodu oku" in command:
                read_last_code(kod_yazici)
                continue
                
            komut_sayısı += 1
            print(f"\n🔹 Komut #{komut_sayısı}: {command}")
            execute_command(kod_yazici, command)
            
        except KeyboardInterrupt:
            print(f"\n📊 Toplam {komut_sayısı} komut işlendi.")
            speak("Program durduruldu. Kodlarınız dosyalara kaydedildi.")
            break
        except Exception as e:
            print(f"❌ Hata: {e}")
            speak("Bir hata oluştu, devam ediliyor.")

if __name__ == "__main__":
    main()
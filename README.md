# 🎤 Türkçe Sesli Kod Asistanı

Bu proje, görme engelli ve fiziksel engelli kullanıcıların sesli komutlarla Python kodları yazmasına yardımcı olan bir sesli kod asistanıdır. Kullanıcılar sesli komutlar vererek kod yazabilir, yazdıkları kodları sesli olarak duyabilir ve dosyalara otomatik olarak kaydedebilirler.

## ✨ Özellikler

- 🎙️ **Türkçe Sesli Komutlar**: Türkçe sesli komutlarla kod yazma
- 🔊 **Sesli Geri Bildirim**: Yazılan kodları Türkçe olarak sesli okuma
- 💾 **Otomatik Kayıt**: Kodları otomatik olarak dosyalara kaydetme
- 🌐 **Çevrimdışı Çalışma**: İnternet bağlantısı olmadan da çalışabilir
- 📚 **Geniş Kod Kütüphanesi**: 20+ hazır kod şablonu
- 🎯 **Erişilebilirlik**: Görme engelli kullanıcılar için özel tasarım

## 🚀 Kurulum

### 1. Gereksinimler
```bash
pip install speechrecognition
pip install pyttsx3
pip install pyaudio
```

### 2. Windows için PyAudio Kurulumu
Eğer PyAudio kurulumunda sorun yaşıyorsanız:
```bash
pip install pipwin
pipwin install pyaudio
```

### 3. Mikrofon İzinleri
- Windows'ta mikrofon izinlerini kontrol edin
- Ses ayarlarından mikrofonunuzun çalıştığından emin olun

## 🎮 Kullanım

### Ana Program
```bash
python sesli_kod_dosyaya_yazan.py
```

### Gelişmiş Sürüm
```bash
python enhanced_voice_assistant.py
```

## 📝 Mevcut Komutlar

### Temel Komutlar
- **"yazdır"** - Print fonksiyonu oluşturur
- **"ekrana yazdır"** - Değişkenle print kullanır
- **"print fonksiyonu"** - Basit print komutu

### Döngü Komutları
- **"for döngüsü"** - For loop oluşturur
- **"while döngüsü"** - While loop oluşturur
- **"döngü yap"** - Liste üzerinde döngü

### Karar Yapıları
- **"koşul"** / **"eğer koşulu"** - If-else yapısı
- **"koşullu yapı"** - Karmaşık if yapısı

### Fonksiyonlar
- **"fonksiyon tanımla"** - Parametre alan fonksiyon
- **"fonksiyon yap"** - Matematiksel işlem fonksiyonu

### Veri Yapıları
- **"liste oluştur"** - Liste oluşturma ve işlemleri
- **"sözlük oluştur"** - Dictionary oluşturma

### Hata Yönetimi
- **"hata yakala"** - Try-except yapısı
- **"güvenli kod"** - Kapsamlı hata yönetimi

### Sınıflar
- **"sınıf tanımla"** - OOP sınıf yapısı
- **"nesne oluştur"** - Sınıf örnekleri

### Dosya İşlemleri
- **"dosya oku"** - Dosya okuma
- **"dosya yaz"** - Dosya yazma

### Matematik
- **"matematik"** - Math kütüphanesi kullanımı

### Özel Komutlar
- **"kodu oku"** - Son yazılan kodu sesli olarak okur
- **"dosya göster"** - Oluşturulan dosya içeriğini gösterir
- **"yardım"** - Komut listesini gösterir
- **"çıkış"** - Programı kapatır

## 📁 Dosya Yapısı

```
disabilities_python/
├── sesli_kod_dosyaya_yazan.py      # Ana program
├── enhanced_voice_assistant.py     # Gelişmiş sürüm
├── import speech_recognition as sr.py  # Basit sürüm
├── üretilen_kodlar.py              # Ana kod dosyası
├── kod_oturumu_YYYYMMDD_HHMMSS.py  # Oturum bazlı kayıtlar
└── README.md                       # Bu dosya
```

## 🎯 Kullanım Örnekleri

### 1. Basit Print Komutu
**Ses Komutu**: "yazdır"
**Oluşturulan Kod**:
```python
print("Merhaba Dünya!")
```

### 2. For Döngüsü
**Ses Komutu**: "for döngüsü"
**Oluşturulan Kod**:
```python
for i in range(10):
    print(f"Sayı: {i}")
```

### 3. Fonksiyon Tanımlama
**Ses Komutu**: "fonksiyon tanımla"
**Oluşturulan Kod**:
```python
def selamla(isim):
    """
    Verilen isim ile selamlama yapar
    """
    return f"Merhaba {isim}!"

# Fonksiyonu kullan
sonuç = selamla("Ali")
print(sonuç)
```

## 🔧 Özelleştirme

### Yeni Komut Ekleme
`sesli_kod_dosyaya_yazan.py` dosyasındaki `code_snippets` sözlüğüne yeni komutlar ekleyebilirsiniz:

```python
"yeni_komut": {
    'kod': 'print("Yeni kod buraya")',
    'açıklama': 'Yeni komutun açıklaması'
}
```

### Ses Ayarları
`speak()` fonksiyonunda ses hızı ve ses düzeyini ayarlayabilirsiniz:

```python
engine.setProperty('rate', 150)    # Konuşma hızı
engine.setProperty('volume', 0.8)  # Ses düzeyi (0.0-1.0)
```

## 🐛 Sorun Giderme

### Mikrofon Tanınmıyor
- Windows ses ayarlarından mikrofonunuzu kontrol edin
- Mikrofon izinlerini kontrol edin
- PyAudio'nun doğru kurulduğundan emin olun

### Ses Tanıma Çalışmıyor
- İnternet bağlantınızı kontrol edin (Google Speech API için)
- Mikrofonunuza yakın ve net konuşun
- Çevresel gürültüyü azaltın

### Ses Çıkışı Yok
- Hoparlör/kulaklık bağlantısını kontrol edin
- pyttsx3'ün doğru kurulduğundan emin olun
- Sistem ses düzeyini kontrol edin

## 🤝 Katkıda Bulunma

1. Bu projeyi fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/YeniOzellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/YeniOzellik`)
5. Pull Request oluşturun

## 📜 Lisans

Bu proje açık kaynak kodludur. Eğitim ve kişisel kullanım için özgürce kullanabilirsiniz.

## 🙏 Teşekkürler

- **SpeechRecognition** kütüphanesi için
- **pyttsx3** text-to-speech kütüphanesi için
- Görme engelli geliştiriciler topluluğu için ilham

## 📞 İletişim

Sorularınız veya önerileriniz için:
- GitHub Issues bölümünü kullanın
- Projeyi geliştirmek için pull request gönderin

---

**Not**: Bu proje özellikle erişilebilirlik ihtiyaçları olan kullanıcılar için tasarlanmıştır. Sürekli olarak geliştirme ve iyileştirme halindedir.

## 🌟 Gelecek Özellikler

- [ ] Daha fazla programlama dili desteği
- [ ] Özelleştirilebilir ses komutları
- [ ] Kod çalıştırma ve test özellikleri
- [ ] GitHub entegrasyonu
- [ ] Kod versiyonlama sistemi
- [ ] Ekip çalışması desteği
- [ ] Web arayüzü

---

**🎯 Amacımız**: Teknolojinin herkesi kapsayıcı olması ve programlamanın tüm kullanıcılar için erişilebilir olması.
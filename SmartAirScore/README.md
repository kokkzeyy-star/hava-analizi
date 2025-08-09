# SmartAirScore - AI Tabanlı Hava Kalitesi Skorlama Sistemi

SmartAirScore, ortamınızın hava kalitesini değerlendirmek için geliştirilmiş yapay zeka destekli bir web uygulamasıdır. Kullanıcıların girdiği parametrelere göre hava kalitesi skoru hesaplar ve detaylı öneriler sunar.

## 🚀 Özellikler

- **AI Destekli Skorlama**: Gelişmiş yapay zeka algoritmaları ile hassas skorlama
- **Gerçek Zamanlı Hesaplama**: Anında hesaplama ve sonuç gösterimi
- **Detaylı Analiz**: Kapsamlı sonuç analizi ve öneriler
- **Geçmiş Kayıtlar**: Önceki ölçümlerinizi saklama ve görüntüleme
- **Modern Arayüz**: Kullanıcı dostu ve responsive tasarım
- **API Desteği**: RESTful API ile entegrasyon imkanı

## 📊 Hesaplama Parametreleri

- **Sıcaklık** (°C): İdeal aralık 18-24°C
- **Nem** (%): İdeal aralık %30-60
- **CO₂ Seviyesi** (ppm): İdeal aralık 400-1000 ppm
- **Ortam Alanı** (m²): Kişi başına alan hesaplaması
- **Kişi Sayısı**: Ortam yoğunluğu hesaplaması
- **Havalandırma Durumu**: Mükemmel, İyi, Orta, Kötü, Yok
- **Konum**: Ölçüm yapılan yer

## 🎯 Skorlama Sistemi

- **80-100**: Mükemmel (Yeşil)
- **60-79**: İyi (Mavi)
- **40-59**: Orta (Sarı)
- **20-39**: Kötü (Kırmızı)
- **0-19**: Tehlikeli (Koyu Kırmızı)

## 🛠️ Teknoloji Stack'i

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **AI**: Custom Machine Learning Algorithm

## 📦 Kurulum

### Gereksinimler

- Python 3.8+
- pip (Python package manager)

### Adımlar

1. **Projeyi klonlayın**
   ```bash
   git clone https://github.com/yourusername/SmartAirScore.git
   cd SmartAirScore
   ```

2. **Sanal ortam oluşturun (önerilen)**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Gerekli kütüphaneleri yükleyin**
   ```bash
   pip install -r requirements.txt
   ```

4. **Uygulamayı başlatın**
   ```bash
   python app.py
   ```

5. **Tarayıcınızda açın**
   ```
   http://localhost:5000
   ```

## 🎨 Kullanım

### Ana Sayfa
- Hava kalitesi hesaplama formunu doldurun
- Tüm gerekli alanları eksiksiz doldurun
- "Hava Kalitesi Skorunu Hesapla" butonuna tıklayın

### Sonuç Sayfası
- Hesaplanan skoru görüntüleyin
- Detaylı analiz ve önerileri inceleyin
- Sonucu yazdırın veya paylaşın

### Geçmiş Kayıtlar
- Önceki ölçümlerinizi görüntüleyin
- İstatistikleri inceleyin
- Kayıtları filtreleyin

## 🔧 API Kullanımı

### Hava Kalitesi Hesaplama API

**Endpoint**: `POST /api/calculate`

**Request Body**:
```json
{
    "temperature": 22.5,
    "humidity": 45.0,
    "co2_level": 800,
    "room_area": 25.0,
    "people_count": 5,
    "ventilation_status": "good"
}
```

**Response**:
```json
{
    "success": true,
    "air_quality_score": 75.5,
    "score_level": "İyi"
}
```

## 📁 Proje Yapısı

```
SmartAirScore/
├── app.py                 # Ana Flask uygulaması
├── requirements.txt       # Python bağımlılıkları
├── README.md             # Proje dokümantasyonu
├── templates/            # HTML template'leri
│   ├── base.html         # Temel template
│   ├── index.html        # Ana sayfa
│   ├── result.html       # Sonuç sayfası
│   ├── history.html      # Geçmiş kayıtlar
│   └── about.html        # Hakkında sayfası
├── static/               # Statik dosyalar
│   ├── css/
│   │   └── style.css     # Özel CSS stilleri
│   └── js/
│       └── app.js        # JavaScript fonksiyonları
└── smartairscore.db      # SQLite veritabanı
```

## 🤝 Katkıda Bulunma

1. Bu repository'yi fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add some amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakın.

## 📞 İletişim

- **E-posta**: info@smartairscore.com
- **Website**: www.smartairscore.com
- **Telefon**: +90 212 XXX XX XX

## 🙏 Teşekkürler

- Flask framework'ü için
- Bootstrap UI framework'ü için
- Font Awesome ikonları için
- Tüm katkıda bulunanlara

---

**Not**: Bu proje eğitim amaçlı geliştirilmiştir. Ticari kullanım için ek geliştirmeler gerekebilir.

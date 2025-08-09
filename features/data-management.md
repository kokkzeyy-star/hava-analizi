# 📊 Veri Yönetimi ve Geçmiş

## Özellik Açıklaması
SQLite veritabanı ile hava kalitesi kayıtlarının saklanması ve yönetimi.

## Ana Özellikler
- **Otomatik Kayıt**: Her analiz otomatik veritabanına kaydedilir
- **Geçmiş Görüntüleme**: Son 20 kayıt listeleme
- **Zaman Damgası**: Her kayıt için tarih/saat bilgisi
- **Veri İntegrasyonu**: AI model eğitimi için veri kaynağı

## Veri Modeli
```python
class AirQualityRecord:
    - id: Primary key
    - temperature: Sıcaklık (°C)
    - humidity: Nem (%)
    - co2_level: CO₂ (PPM)
    - room_area: Alan (m²)
    - people_count: Kişi sayısı
    - air_quality_score: Hesaplanan skor
    - timestamp: Kayıt zamanı
```

## API Endpoints
- `GET /gecmis` - Geçmiş kayıtları görüntüle
- `POST /api/hava-kalitesi` - Yeni kayıt ekle
- `POST /api/ai-train` - AI modelini eğit

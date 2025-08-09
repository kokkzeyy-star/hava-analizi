# 🤖 Otomasyon Agent Sistemi

## Özellik Açıklaması
Hava kalitesi analizleri için otomatik görevleri yürüten, threading tabanlı basit agent sistemi.

## Ana Özellikler
- **Görev Tabanlı**: Her görev bağımsız çalışır
- **Zamanlanmış Çalıştırma**: Belirli aralıklarla otomatik çalışma
- **Web Kontrol Paneli**: Browser üzerinden agent yönetimi
- **Gerçek Zamanlı Durum**: Görev durumları ve istatistikler

## Varsayılan Görevler

### 🔄 Otomatik Veri Üretimi
- **Aralık**: 5 dakikada bir
- **Durum**: Başlangıçta kapalı
- **İşlev**: Gerçekçi örnek hava kalitesi verileri üretir
- **Kullanım**: Test ve demo amaçlı

### 🧠 Otomatik AI Eğitimi  
- **Aralık**: 10 dakikada bir
- **Durum**: Aktif
- **İşlev**: Yeterli veri varsa AI modelini otomatik eğitir
- **Koşul**: En az 15 kayıt gerekli

### 🗑️ Eski Kayıt Temizleme
- **Aralık**: 24 saatte bir
- **Durum**: Aktif  
- **İşlev**: 30 günden eski kayıtları siler
- **Amaç**: Veritabanı boyutunu kontrol altında tutar

### ❤️ Sistem Sağlık Kontrolü
- **Aralık**: 2 dakikada bir
- **Durum**: Aktif
- **İşlev**: Veritabanı ve AI model durumunu kontrol eder
- **Loglama**: Sistem durumunu loglar

## Web Kontrol Paneli

### Erişim
- **Konum**: Ana sayfada "Agent" butonu
- **Modal**: Bootstrap modal ile açılır
- **Gerçek Zamanlı**: Durum güncellemeleri

### Kontroller
- **Agent Başlat/Durdur**: Ana kontrol
- **Görev Aktif/Pasif**: Her görev için ayrı kontrol
- **Durum Yenile**: Manuel güncelleme
- **İstatistikler**: Çalışma sayıları ve zamanları

## Teknik Detaylar

### Threading
```python
# Daemon thread olarak çalışır
self.thread = threading.Thread(target=self._run_loop, daemon=True)
```

### Görev Sınıfı
```python
class Task:
    - name: Görev adı
    - action: Çalıştırılacak fonksiyon
    - interval: Çalışma aralığı (saniye)
    - enabled: Aktif/pasif durumu
    - last_run: Son çalışma zamanı
    - run_count: Toplam çalışma sayısı
```

### Flask App Context
```python
# Flask app context'i içinde çalışır
with self.app.app_context():
    task.execute()
```

## API Endpoints

- `GET /api/agent/status` - Agent durumu
- `POST /api/agent/start` - Agent başlat
- `POST /api/agent/stop` - Agent durdur
- `POST /api/agent/task/{name}/enable` - Görev aktif et
- `POST /api/agent/task/{name}/disable` - Görev pasif et

## Kullanım Senaryoları

### 1. Demo Modu
- Otomatik veri üretimini aktif et
- Sistem sürekli yeni veriler üretir
- AI modeli otomatik eğitilir

### 2. Üretim Modu
- Sadece gerekli görevleri aktif tut
- Temizlik ve sağlık kontrolü çalışsın
- Veri üretimi kapalı

### 3. Geliştirme Modu
- Tüm görevleri test et
- Kısa aralıklarla çalıştır
- Logları takip et

## Güvenlik ve Performans

### Threading Safety
- Flask app context kullanımı
- Database session yönetimi
- Exception handling

### Resource Management
- Daemon threads (ana process kapandığında otomatik kapanır)
- Memory leak önleme
- Connection pooling

### Error Handling
- Try-catch blokları
- Logging sistemi
- Graceful degradation

## Gelecek Geliştirmeler

### Kısa Vadeli
- [ ] Görev priortesi sistemi
- [ ] Email bildirimleri
- [ ] Daha fazla otomasyon görevi

### Orta Vadeli  
- [ ] Cron benzeri zamanlama
- [ ] Görev bağımlılıkları
- [ ] Cluster desteği

### Uzun Vadeli
- [ ] Celery entegrasyonu
- [ ] Kubernetes jobs
- [ ] Mikroservis mimarisi

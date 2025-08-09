# 🤖 AI Destekli Hava Kalitesi Analizörü

**Scikit-learn** tabanlı yapay zeka ile hava kalitesi analizi ve akıllı havalandırma önerileri.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-v2.3+-green.svg)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-v1.7+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Özellikler

- 🧠 **Random Forest AI** ile hava kalitesi tahmini
- 📊 **AI vs Geleneksel** yöntem karşılaştırması  
- 🎯 **Akıllı öneriler** ve içgörüler
- 🌐 **Modern web arayüzü** (Bootstrap)
- 📈 **Otomatik model eğitimi**
- 💾 **Geçmiş kayıtları** ve analiz

## 🚀 Hızlı Başlangıç

```bash
# Repository'yi klonla
git clone https://github.com/USERNAME/ai-hava-kalitesi-analizoru.git
cd ai-hava-kalitesi-analizoru

# Bağımlılıkları kur
pip install -r requirements.txt

# Uygulamayı başlat
python app.py
```

**Tarayıcıda aç:** http://127.0.0.1:8080

### Windows Kullanıcıları
```cmd
kurulum_kontrol.bat  # Kurulum kontrolü
baslat.bat          # Uygulamayı başlat
```

## 🤖 AI Nasıl Çalışır?

1. **Veri Girişi**: Sıcaklık, nem, CO₂, alan, kişi sayısı
2. **AI Analizi**: Random Forest algoritması ile skor hesaplama
3. **Akıllı Öneriler**: Özellik önem analizi ve öneriler
4. **Model Eğitimi**: 10+ kayıt sonrası otomatik eğitim

## 📁 Özellikler

- [`features/ai-analysis.md`](features/ai-analysis.md) - AI algoritma detayları
- [`features/web-interface.md`](features/web-interface.md) - Web arayüzü özellikleri  
- [`features/data-management.md`](features/data-management.md) - Veri yönetimi
- [`features/model-training.md`](features/model-training.md) - Model eğitim süreci

## 🛠️ Teknolojiler

- **Backend**: Flask, SQLAlchemy
- **AI/ML**: Scikit-learn, NumPy, Pandas
- **Frontend**: Bootstrap 5, JavaScript
- **Database**: SQLite

## 📊 Örnek Kullanım

```python
from ai_model import AirQualityAI

ai = AirQualityAI()
score = ai.predict_score(
    temperature=22,    # °C
    humidity=45,       # %
    co2_level=450,     # PPM
    room_area=25,      # m²
    people_count=3     # kişi
)
print(f"Hava kalitesi skoru: {score}/100")
```

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

## 📄 Lisans

Bu proje [MIT](LICENSE) lisansı altında lisanslanmıştır.

---

⭐ **Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!**

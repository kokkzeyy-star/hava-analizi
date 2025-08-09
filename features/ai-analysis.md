# 🤖 AI Destekli Hava Kalitesi Analizi

## Özellik Açıklaması
Scikit-learn Random Forest algoritması kullanarak hava kalitesi skorunu tahmin eder ve akıllı öneriler sunar.

## Nasıl Çalışır
1. **Veri Toplama**: Kullanıcı sıcaklık, nem, CO₂, alan ve kişi sayısı girer
2. **AI Tahmin**: Random Forest modeli 0-100 arası skor hesaplar
3. **Özellik Analizi**: En kritik faktörleri belirler
4. **Akıllı Öneriler**: AI destekli havalandırma önerileri sunar

## Teknik Detaylar
- **Algoritma**: Random Forest (100 ağaç)
- **Özellikler**: 6 boyutlu vektör
- **Normalizasyon**: StandardScaler
- **Performans**: MSE ve R² metrikleri

## Kullanım
```python
from ai_model import AirQualityAI

ai = AirQualityAI()
ai.load_model()  # Varsa kaydedilmiş modeli yükle
score = ai.predict_score(22, 45, 450, 25, 3)
```

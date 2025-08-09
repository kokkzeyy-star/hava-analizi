# 🧠 Otomatik Model Eğitimi

## Özellik Açıklaması
Kullanıcı verilerinden öğrenen ve sürekli gelişen AI modeli eğitim sistemi.

## Eğitim Süreci
1. **Veri Toplama**: En az 10 kayıt gerekli
2. **Veri Hazırlama**: Özellik vektörü oluşturma
3. **Eğitim/Test Bölme**: %80 eğitim, %20 test
4. **Model Eğitimi**: Random Forest algoritması
5. **Performans Değerlendirme**: MSE ve R² hesaplama
6. **Model Kaydetme**: Joblib ile serileştirme

## Otomatik Özellikler
- **Dinamik Eğitim**: Web arayüzünden tek tıkla
- **Model Persistence**: Otomatik kaydet/yükle
- **Performans Takibi**: Eğitim sonrası metrik raporlama
- **Güven Skoru**: Tahmin güvenilirlik analizi

## Dosyalar
- `ai_model.pkl`: Eğitilmiş model
- `scaler.pkl`: Normalizasyon parametreleri
- `add_sample_data.py`: Örnek veri ekleme scripti

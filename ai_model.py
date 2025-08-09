import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import os

class AirQualityAI:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.model_path = 'ai_model.pkl'
        self.scaler_path = 'scaler.pkl'
        self.is_trained = False
        
    def prepare_training_data(self, records):
        """Veritabanından gelen kayıtları eğitim için hazırlar"""
        if not records:
            return None, None
            
        data = []
        for record in records:
            # Özellik vektörü oluştur
            features = [
                record.temperature,
                record.humidity,
                record.co2_level,
                record.room_area,
                record.people_count,
                record.room_area / record.people_count if record.people_count > 0 else 0
            ]
            data.append(features)
        
        X = np.array(data)
        y = np.array([record.air_quality_score for record in records])
        
        return X, y
    
    def train_model(self, records):
        """AI modelini eğitir"""
        try:
            X, y = self.prepare_training_data(records)
            
            if X is None or len(X) < 10:  # En az 10 kayıt gerekli
                print("Eğitim için yeterli veri yok. En az 10 kayıt gerekli.")
                return False
            
            # Veriyi eğitim ve test olarak böl
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Veriyi normalize et
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # Random Forest modeli oluştur ve eğit
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                random_state=42
            )
            
            self.model.fit(X_train_scaled, y_train)
            
            # Model performansını değerlendir
            y_pred = self.model.predict(X_test_scaled)
            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            print(f"Model eğitildi! MSE: {mse:.2f}, R²: {r2:.3f}")
            
            # Modeli kaydet
            self.save_model()
            self.is_trained = True
            
            return True
            
        except Exception as e:
            print(f"Model eğitimi sırasında hata: {e}")
            return False
    
    def predict_score(self, temperature, humidity, co2_level, room_area, people_count):
        """AI modeli ile hava kalitesi skorunu tahmin eder"""
        if not self.is_trained or self.model is None:
            # Model eğitilmemişse basit hesaplama kullan
            return self.simple_calculation(temperature, humidity, co2_level, room_area, people_count)
        
        try:
            # Özellik vektörü oluştur
            features = np.array([[
                temperature,
                humidity,
                co2_level,
                room_area,
                people_count,
                room_area / people_count if people_count > 0 else 0
            ]])
            
            # Veriyi normalize et
            features_scaled = self.scaler.transform(features)
            
            # Tahmin yap
            predicted_score = self.model.predict(features_scaled)[0]
            
            # Skoru 0-100 arasında sınırla
            return max(0, min(100, round(predicted_score)))
            
        except Exception as e:
            print(f"AI tahmini sırasında hata: {e}")
            # Hata durumunda basit hesaplama kullan
            return self.simple_calculation(temperature, humidity, co2_level, room_area, people_count)
    
    def simple_calculation(self, temperature, humidity, co2_level, room_area, people_count):
        """Basit kural tabanlı hesaplama (AI modeli yoksa)"""
        # Sıcaklık skoru (0-25 puan)
        temp_score = 0
        if 20 <= temperature <= 23:
            temp_score = 25
        elif 18 <= temperature <= 25:
            temp_score = 20
        elif 16 <= temperature <= 27:
            temp_score = 15
        elif 14 <= temperature <= 29:
            temp_score = 10
        else:
            temp_score = 5
        
        # Nem skoru (0-25 puan)
        humidity_score = 0
        if 40 <= humidity <= 60:
            humidity_score = 25
        elif 35 <= humidity <= 65:
            humidity_score = 20
        elif 30 <= humidity <= 70:
            humidity_score = 15
        elif 25 <= humidity <= 75:
            humidity_score = 10
        else:
            humidity_score = 5
        
        # CO2 skoru (0-25 puan)
        co2_score = 0
        if co2_level <= 400:
            co2_score = 25
        elif co2_level <= 600:
            co2_score = 20
        elif co2_level <= 1000:
            co2_score = 15
        elif co2_level <= 2000:
            co2_score = 10
        else:
            co2_score = 5
        
        # Alan ve kişi sayısı skoru (0-25 puan)
        space_per_person = room_area / people_count if people_count > 0 else 0
        space_score = 0
        if space_per_person >= 15:
            space_score = 25
        elif space_per_person >= 10:
            space_score = 20
        elif space_per_person >= 7:
            space_score = 15
        elif space_per_person >= 5:
            space_score = 10
        else:
            space_score = 5
        
        total_score = temp_score + humidity_score + co2_score + space_score
        return max(0, min(100, round(total_score)))
    
    def get_ai_insights(self, temperature, humidity, co2_level, room_area, people_count, score):
        """AI destekli içgörüler ve öneriler"""
        insights = []
        
        # AI modeli eğitilmişse gelişmiş analiz yap
        if self.is_trained and self.model is not None:
            # Özellik önemini al
            feature_importance = self.model.feature_importances_
            feature_names = ['Sıcaklık', 'Nem', 'CO2', 'Alan', 'Kişi Sayısı', 'Kişi Başı Alan']
            
            # En önemli özelliği bul
            most_important_idx = np.argmax(feature_importance)
            most_important_feature = feature_names[most_important_idx]
            importance_score = feature_importance[most_important_idx]
            
            insights.append({
                'type': 'ai_insight',
                'icon': '🤖',
                'title': 'AI Analizi',
                'message': f'En kritik faktör: {most_important_feature} (Önem: %{importance_score*100:.1f})'
            })
            
            # AI modeli güven skoru
            if hasattr(self.model, 'estimators_'):
                predictions = []
                for estimator in self.model.estimators_:
                    features = np.array([[
                        temperature, humidity, co2_level, room_area, people_count,
                        room_area / people_count if people_count > 0 else 0
                    ]])
                    features_scaled = self.scaler.transform(features)
                    pred = estimator.predict(features_scaled)[0]
                    predictions.append(pred)
                
                confidence = 1 - (np.std(predictions) / 100)  # Düşük standart sapma = yüksek güven
                insights.append({
                    'type': 'ai_confidence',
                    'icon': '📊',
                    'title': 'AI Güven Skoru',
                    'message': f'Model güveni: %{confidence*100:.1f}'
                })
        
        # Genel öneriler
        if score >= 80:
            insights.append({
                'type': 'success',
                'icon': '🎉',
                'title': 'Mükemmel Hava Kalitesi!',
                'message': 'AI modeli ortamınızı çok sağlıklı buluyor. Bu koşulları koruyun.'
            })
        elif score >= 60:
            insights.append({
                'type': 'info',
                'icon': '✅',
                'title': 'İyi Hava Kalitesi',
                'message': 'AI analizi ortamınızı genel olarak sağlıklı buluyor.'
            })
        elif score >= 40:
            insights.append({
                'type': 'warning',
                'icon': '⚠️',
                'title': 'Orta Hava Kalitesi',
                'message': 'AI modeli iyileştirme öneriyor.'
            })
        else:
            insights.append({
                'type': 'danger',
                'icon': '🚨',
                'title': 'Düşük Hava Kalitesi',
                'message': 'AI analizi acil önlem alınmasını öneriyor!'
            })
        
        return insights
    
    def save_model(self):
        """Eğitilmiş modeli kaydeder"""
        try:
            if self.model is not None:
                joblib.dump(self.model, self.model_path)
                joblib.dump(self.scaler, self.scaler_path)
                print("Model başarıyla kaydedildi.")
        except Exception as e:
            print(f"Model kaydedilirken hata: {e}")
    
    def load_model(self):
        """Kaydedilmiş modeli yükler"""
        try:
            if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
                self.model = joblib.load(self.model_path)
                self.scaler = joblib.load(self.scaler_path)
                self.is_trained = True
                print("Model başarıyla yüklendi.")
                return True
            return False
        except Exception as e:
            print(f"Model yüklenirken hata: {e}")
            return False
    
    def get_model_status(self):
        """Model durumunu döndürür"""
        return {
            'is_trained': self.is_trained,
            'model_type': 'Random Forest' if self.is_trained else 'Basit Hesaplama',
            'features': ['Sıcaklık', 'Nem', 'CO2', 'Alan', 'Kişi Sayısı', 'Kişi Başı Alan']
        }

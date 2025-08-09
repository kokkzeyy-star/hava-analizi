from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json
from ai_model import AirQualityAI
from automation_agent import automation_agent, setup_default_tasks

app = Flask(__name__)
app.config['SECRET_KEY'] = 'havalandirma-smartair-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///havalandirma.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Veritabanı Modeli - Hava kalitesi kayıtları
class AirQualityRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    co2_level = db.Column(db.Float, nullable=False)
    room_area = db.Column(db.Float, nullable=False)
    people_count = db.Column(db.Integer, nullable=False)
    air_quality_score = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# Gelişmiş hava kalitesi skorlayıcı ve AI önerileri
class SmartAirQualityAnalyzer:
    def calculate_score(self, temperature, humidity, co2_level, room_area, people_count):
        """Gelişmiş hava kalitesi skorunu hesaplar (0-100 arası)"""
        
        # Sıcaklık skoru (0-25 puan)
        temp_score = 0
        if 20 <= temperature <= 23:
            temp_score = 25  # En ideal sıcaklık
        elif 18 <= temperature <= 25:
            temp_score = 20  # İyi sıcaklık
        elif 16 <= temperature <= 27:
            temp_score = 15  # Kabul edilebilir
        elif 14 <= temperature <= 29:
            temp_score = 10  # Dikkat edilmeli
        else:
            temp_score = 5   # Problemli
        
        # Nem skoru (0-25 puan)
        humidity_score = 0
        if 40 <= humidity <= 60:
            humidity_score = 25  # En ideal nem
        elif 35 <= humidity <= 65:
            humidity_score = 20  # İyi nem
        elif 30 <= humidity <= 70:
            humidity_score = 15  # Kabul edilebilir
        elif 25 <= humidity <= 75:
            humidity_score = 10  # Dikkat edilmeli
        else:
            humidity_score = 5   # Problemli
        
        # CO2 skoru (0-25 puan)
        co2_score = 0
        if co2_level <= 400:
            co2_score = 25  # Dış hava seviyesi
        elif co2_level <= 600:
            co2_score = 20  # İyi hava kalitesi
        elif co2_level <= 1000:
            co2_score = 15  # Kabul edilebilir
        elif co2_level <= 2000:
            co2_score = 10  # Dikkat edilmeli
        else:
            co2_score = 5   # Problemli
        
        # Alan ve kişi sayısı skoru (0-25 puan)
        space_per_person = room_area / people_count if people_count > 0 else 0
        space_score = 0
        if space_per_person >= 15:
            space_score = 25  # Geniş alan
        elif space_per_person >= 10:
            space_score = 20  # İyi alan
        elif space_per_person >= 7:
            space_score = 15  # Kabul edilebilir
        elif space_per_person >= 5:
            space_score = 10  # Dikkat edilmeli
        else:
            space_score = 5   # Problemli
        
        total_score = temp_score + humidity_score + co2_score + space_score
        return max(0, min(100, round(total_score)))
    
    def get_ai_recommendations(self, temperature, humidity, co2_level, room_area, people_count, score):
        """Yapay zeka tabanlı öneriler üretir"""
        recommendations = []
        
        # Genel hava kalitesi önerileri
        if score >= 80:
            recommendations.append({
                'type': 'success',
                'icon': '🎉',
                'title': 'Mükemmel Hava Kalitesi!',
                'message': 'Ortamınız çok sağlıklı. Bu koşulları koruyun.'
            })
        elif score >= 60:
            recommendations.append({
                'type': 'info',
                'icon': '✅',
                'title': 'İyi Hava Kalitesi',
                'message': 'Ortamınız genel olarak sağlıklı, küçük iyileştirmeler yapabilirsiniz.'
            })
        elif score >= 40:
            recommendations.append({
                'type': 'warning',
                'icon': '⚠️',
                'title': 'Orta Hava Kalitesi',
                'message': 'Ortamınızda iyileştirme yapılması gerekiyor.'
            })
        else:
            recommendations.append({
                'type': 'danger',
                'icon': '🚨',
                'title': 'Düşük Hava Kalitesi',
                'message': 'Acil önlem alınması gerekiyor!'
            })
        
        # Sıcaklık önerileri
        if temperature < 18:
            recommendations.append({
                'type': 'warning',
                'icon': '❄️',
                'title': 'Düşük Sıcaklık',
                'message': f'Sıcaklık {temperature}°C çok düşük. Isıtma sistemini kontrol edin.'
            })
        elif temperature > 26:
            recommendations.append({
                'type': 'warning',
                'icon': '🔥',
                'title': 'Yüksek Sıcaklık',
                'message': f'Sıcaklık {temperature}°C çok yüksek. Soğutma sistemini kontrol edin.'
            })
        
        # Nem önerileri
        if humidity < 30:
            recommendations.append({
                'type': 'info',
                'icon': '💧',
                'title': 'Düşük Nem',
                'message': f'Nem %{humidity} çok düşük. Nemlendirici kullanmayı düşünün.'
            })
        elif humidity > 70:
            recommendations.append({
                'type': 'warning',
                'icon': '💦',
                'title': 'Yüksek Nem',
                'message': f'Nem %{humidity} çok yüksek. Nem alma cihazı kullanmayı düşünün.'
            })
        
        # CO2 önerileri
        if co2_level > 1000:
            recommendations.append({
                'type': 'danger',
                'icon': '🌬️',
                'title': 'Yüksek CO₂ Seviyesi',
                'message': f'CO₂ seviyesi {co2_level} PPM çok yüksek. Acil havalandırma gerekli!'
            })
        elif co2_level > 600:
            recommendations.append({
                'type': 'warning',
                'icon': '🪟',
                'title': 'CO₂ Seviyesi Yükseliyor',
                'message': f'CO₂ seviyesi {co2_level} PPM. Pencere açın veya havalandırma sistemini çalıştırın.'
            })
        
        # Alan ve kişi sayısı önerileri
        space_per_person = room_area / people_count if people_count > 0 else 0
        if space_per_person < 7:
            recommendations.append({
                'type': 'warning',
                'icon': '👥',
                'title': 'Kalabalık Ortam',
                'message': f'Kişi başına {space_per_person:.1f} m² alan çok az. Ortamı havalandırın.'
            })
        
        # Havalandırma önerileri
        if score < 60:
            recommendations.append({
                'type': 'info',
                'icon': '🌪️',
                'title': 'Havalandırma Önerisi',
                'message': 'Düzenli havalandırma yapın. En az günde 3-4 kez 15-20 dakika.'
            })
        
        # Sağlık önerileri
        if score < 40:
            recommendations.append({
                'type': 'danger',
                'icon': '🏥',
                'title': 'Sağlık Uyarısı',
                'message': 'Bu ortamda uzun süre kalmayın. Gerekirse maske kullanın.'
            })
        
        return recommendations

analyzer = SmartAirQualityAnalyzer()
ai_analyzer = AirQualityAI()

@app.route('/')
def index():
    """Ana sayfa - Sadece hava kalitesi ölçümü"""
    # AI modelini yüklemeye çalış
    ai_analyzer.load_model()
    return render_template('index.html')

# Hava kalitesi endpoint'i
@app.route('/api/hava-kalitesi', methods=['POST'])
def hava_kalitesi_api():
    """Hava kalitesi skoru hesaplama ve AI önerileri"""
    try:
        data = request.get_json()
        
        temperature = float(data['temperature'])
        humidity = float(data['humidity'])
        co2_level = float(data['co2_level'])
        room_area = float(data['room_area'])
        people_count = int(data['people_count'])
        
        # AI modeli ile skor hesapla
        ai_score = ai_analyzer.predict_score(temperature, humidity, co2_level, room_area, people_count)
        
        # Geleneksel skor hesapla (karşılaştırma için)
        traditional_score = analyzer.calculate_score(temperature, humidity, co2_level, room_area, people_count)
        
        # AI önerileri al
        recommendations = ai_analyzer.get_ai_insights(
            temperature, humidity, co2_level, room_area, people_count, ai_score
        )
        
        # Geleneksel önerileri de ekle
        traditional_recommendations = analyzer.get_ai_recommendations(
            temperature, humidity, co2_level, room_area, people_count, traditional_score
        )
        recommendations.extend(traditional_recommendations)
        
        # Veritabanına kaydet
        record = AirQualityRecord(
            temperature=temperature,
            humidity=humidity,
            co2_level=co2_level,
            room_area=room_area,
            people_count=people_count,
            air_quality_score=ai_score
        )
        
        db.session.add(record)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'ai_score': ai_score,
            'traditional_score': traditional_score,
            'score_level': get_score_level(ai_score),
            'recommendations': recommendations,
            'ai_model_status': ai_analyzer.get_model_status(),
            'details': {
                'temperature': temperature,
                'humidity': humidity,
                'co2_level': co2_level,
                'room_area': room_area,
                'people_count': people_count,
                'space_per_person': round(room_area / people_count, 1) if people_count > 0 else 0
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

def get_score_level(score):
    """Skor seviyesini belirle"""
    if score >= 80:
        return 'Mükemmel'
    elif score >= 60:
        return 'İyi'
    elif score >= 40:
        return 'Orta'
    elif score >= 20:
        return 'Kötü'
    else:
        return 'Tehlikeli'

@app.route('/gecmis')
def history():
    """Geçmiş hava kalitesi kayıtları"""
    records = AirQualityRecord.query.order_by(AirQualityRecord.timestamp.desc()).limit(20).all()
    return render_template('history.html', records=records)

@app.route('/api/ai-train', methods=['POST'])
def train_ai_model():
    """AI modelini eğitir"""
    try:
        # Tüm kayıtları al
        records = AirQualityRecord.query.all()
        
        if len(records) < 10:
            return jsonify({
                'success': False,
                'error': 'Eğitim için en az 10 kayıt gerekli. Mevcut: ' + str(len(records))
            }), 400
        
        # AI modelini eğit
        success = ai_analyzer.train_model(records)
        
        if success:
            return jsonify({
                'success': True,
                'message': f'AI modeli başarıyla eğitildi! {len(records)} kayıt kullanıldı.',
                'model_status': ai_analyzer.get_model_status()
            })
        else:
            return jsonify({
                'success': False,
                'error': 'AI modeli eğitilemedi.'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/ai-status')
def get_ai_status():
    """AI model durumunu döndürür"""
    return jsonify({
        'success': True,
        'model_status': ai_analyzer.get_model_status()
    })

# Agent API Endpoints
@app.route('/api/agent/status')
def get_agent_status():
    """Agent durumunu döndürür"""
    return jsonify({
        'success': True,
        'running': automation_agent.running,
        'tasks': automation_agent.get_task_status()
    })

@app.route('/api/agent/start', methods=['POST'])
def start_agent():
    """Agent'ı başlatır"""
    try:
        if not automation_agent.running:
            automation_agent.start()
            return jsonify({
                'success': True,
                'message': 'Otomasyon Agent başlatıldı!'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Agent zaten çalışıyor!'
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/agent/stop', methods=['POST'])
def stop_agent():
    """Agent'ı durdurur"""
    try:
        automation_agent.stop()
        return jsonify({
            'success': True,
            'message': 'Otomasyon Agent durduruldu!'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/agent/task/<task_name>/enable', methods=['POST'])
def enable_agent_task(task_name):
    """Agent görevini aktif eder"""
    try:
        automation_agent.enable_task(task_name)
        return jsonify({
            'success': True,
            'message': f'Görev aktif edildi: {task_name}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/agent/task/<task_name>/disable', methods=['POST'])
def disable_agent_task(task_name):
    """Agent görevini devre dışı bırakır"""
    try:
        automation_agent.disable_task(task_name)
        return jsonify({
            'success': True,
            'message': f'Görev devre dışı bırakıldı: {task_name}'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Agent'ı kurulum ve başlatma
        automation_agent.set_app_context(app, db)
        setup_default_tasks()
        automation_agent.start()
        
    app.run(debug=True, host='127.0.0.1', port=8080)

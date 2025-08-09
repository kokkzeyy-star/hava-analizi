from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import FloatField, IntegerField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, NumberRange
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'smartairscore-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smartairscore.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Veritabanı Modeli
class AirQualityRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)
    co2_level = db.Column(db.Float, nullable=False)
    room_area = db.Column(db.Float, nullable=False)
    people_count = db.Column(db.Integer, nullable=False)
    ventilation_status = db.Column(db.String(20), nullable=False)
    location = db.Column(db.String(50), nullable=False)
    city = db.Column(db.String(50), nullable=False)
    air_quality_score = db.Column(db.Float, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

# Form Sınıfı
class AirQualityForm(FlaskForm):
    temperature = FloatField('Sıcaklık (°C)', validators=[DataRequired(), NumberRange(min=-20, max=50)])
    humidity = FloatField('Nem (%)', validators=[DataRequired(), NumberRange(min=0, max=100)])
    co2_level = FloatField('CO₂ Seviyesi (PPM)', validators=[DataRequired(), NumberRange(min=300, max=5000)])
    room_area = FloatField('Ortam Alanı (m²)', validators=[DataRequired(), NumberRange(min=1, max=1000)])
    people_count = IntegerField('Kişi Sayısı', validators=[DataRequired(), NumberRange(min=1, max=100)])
    ventilation_status = SelectField('Havalandırma Durumu', choices=[
        ('excellent', 'Mükemmel'),
        ('good', 'İyi'),
        ('fair', 'Orta'),
        ('poor', 'Kötü'),
        ('none', 'Yok')
    ], validators=[DataRequired()])
    location = SelectField('Konum', choices=[
        ('ev', 'Ev'),
        ('ofis', 'Ofis'),
        ('sinif', 'Sınıf'),
        ('toplanti_odasi', 'Toplantı Odası'),
        ('kutuphane', 'Kütüphane'),
        ('restoran', 'Restoran'),
        ('spor_salonu', 'Spor Salonu'),
        ('hastane', 'Hastane'),
        ('otobus', 'Otobüs'),
        ('ucak', 'Uçak'),
        ('diger', 'Diğer')
    ], validators=[DataRequired()])
    city = SelectField('Şehir', choices=[
        ('adana', 'Adana'),
        ('adiyaman', 'Adıyaman'),
        ('afyonkarahisar', 'Afyonkarahisar'),
        ('agri', 'Ağrı'),
        ('amasya', 'Amasya'),
        ('ankara', 'Ankara'),
        ('antalya', 'Antalya'),
        ('artvin', 'Artvin'),
        ('aydin', 'Aydın'),
        ('balikesir', 'Balıkesir'),
        ('bilecik', 'Bilecik'),
        ('bingol', 'Bingöl'),
        ('bitlis', 'Bitlis'),
        ('bolu', 'Bolu'),
        ('burdur', 'Burdur'),
        ('bursa', 'Bursa'),
        ('canakkale', 'Çanakkale'),
        ('cankiri', 'Çankırı'),
        ('corum', 'Çorum'),
        ('denizli', 'Denizli'),
        ('diyarbakir', 'Diyarbakır'),
        ('edirne', 'Edirne'),
        ('elazig', 'Elazığ'),
        ('erzincan', 'Erzincan'),
        ('erzurum', 'Erzurum'),
        ('eskisehir', 'Eskişehir'),
        ('gaziantep', 'Gaziantep'),
        ('giresun', 'Giresun'),
        ('gumushane', 'Gümüşhane'),
        ('hakkari', 'Hakkari'),
        ('hatay', 'Hatay'),
        ('isparta', 'Isparta'),
        ('mersin', 'Mersin'),
        ('istanbul', 'İstanbul'),
        ('izmir', 'İzmir'),
        ('kars', 'Kars'),
        ('kastamonu', 'Kastamonu'),
        ('kayseri', 'Kayseri'),
        ('kirklareli', 'Kırklareli'),
        ('kirsehir', 'Kırşehir'),
        ('kocaeli', 'Kocaeli'),
        ('konya', 'Konya'),
        ('kutahya', 'Kütahya'),
        ('malatya', 'Malatya'),
        ('manisa', 'Manisa'),
        ('kahramanmaras', 'Kahramanmaraş'),
        ('mardin', 'Mardin'),
        ('mugla', 'Muğla'),
        ('mus', 'Muş'),
        ('nevsehir', 'Nevşehir'),
        ('nigde', 'Niğde'),
        ('ordu', 'Ordu'),
        ('rize', 'Rize'),
        ('sakarya', 'Sakarya'),
        ('samsun', 'Samsun'),
        ('siirt', 'Siirt'),
        ('sinop', 'Sinop'),
        ('sivas', 'Sivas'),
        ('tekirdag', 'Tekirdağ'),
        ('tokat', 'Tokat'),
        ('trabzon', 'Trabzon'),
        ('tunceli', 'Tunceli'),
        ('sanliurfa', 'Şanlıurfa'),
        ('usak', 'Uşak'),
        ('van', 'Van'),
        ('yozgat', 'Yozgat'),
        ('zonguldak', 'Zonguldak'),
        ('aksaray', 'Aksaray'),
        ('bayburt', 'Bayburt'),
        ('karaman', 'Karaman'),
        ('kirikkale', 'Kırıkkale'),
        ('batman', 'Batman'),
        ('sirnak', 'Şırnak'),
        ('bartin', 'Bartın'),
        ('ardahan', 'Ardahan'),
        ('igdir', 'Iğdır'),
        ('yalova', 'Yalova'),
        ('karabuk', 'Karabük'),
        ('kilis', 'Kilis'),
        ('osmaniye', 'Osmaniye'),
        ('duzce', 'Düzce')
    ], validators=[DataRequired()])
    submit = SubmitField('Hava Kalitesi Skorunu Hesapla')

# AI Hava Kalitesi Skorlama Sistemi
class AirQualityScorer:
    def __init__(self):
        # Şehir bazlı hava kalitesi faktörleri (0-100 arası)
        self.city_air_quality = {
            'istanbul': 65,  # Trafik yoğunluğu, sanayi
            'ankara': 75,    # Orta yoğunluk
            'izmir': 80,     # Deniz kıyısı, daha iyi hava
            'bursa': 70,     # Sanayi
            'antalya': 85,   # Turizm, temiz hava
            'adana': 60,     # Sanayi, tarım
            'konya': 75,     # Orta yoğunluk
            'gaziantep': 65, # Sanayi
            'kayseri': 80,   # Orta yoğunluk
            'mersin': 75,    # Liman, sanayi
            'diyarbakir': 70, # Orta yoğunluk
            'samsun': 80,    # Karadeniz, temiz hava
            'denizli': 75,    # Orta yoğunluk
            'eskisehir': 85, # Üniversite şehri, temiz
            'malatya': 80,   # Orta yoğunluk
            'erzurum': 90,   # Yüksek rakım, temiz hava
            'van': 85,       # Göl, temiz hava
            'batman': 55,    # Petrol sanayi
            'elazig': 80,    # Orta yoğunluk
            'ordu': 85,      # Karadeniz, temiz
            'trabzon': 80,   # Karadeniz, orta yoğunluk
            'rize': 90,      # Karadeniz, çok temiz
            'artvin': 95,    # Karadeniz, en temiz
            'giresun': 85,   # Karadeniz, temiz
            'gumushane': 90, # Karadeniz, temiz
            'bayburt': 90,   # Yüksek rakım, temiz
            'erzincan': 85,  # Yüksek rakım, temiz
            'tunceli': 90,   # Dağlık, temiz
            'bingol': 85,    # Yüksek rakım, temiz
            'mus': 85,       # Yüksek rakım, temiz
            'bitlis': 90,    # Dağlık, temiz
            'hakkari': 95,   # Dağlık, çok temiz
            'sirnak': 90,    # Dağlık, temiz
            'siirt': 85,     # Orta yoğunluk
            'mardin': 80,    # Orta yoğunluk
            'sanliurfa': 65, # Tarım, orta yoğunluk
            'kilis': 75,     # Orta yoğunluk
            'osmaniye': 70,  # Orta yoğunluk
            'kahramanmaras': 65, # Sanayi, orta yoğunluk
            'hatay': 70,     # Orta yoğunluk
            'adana': 60,     # Sanayi, tarım
            'mersin': 75,    # Liman, sanayi
            'antalya': 85,   # Turizm, temiz hava
            'burdur': 80,    # Orta yoğunluk
            'isparta': 85,   # Göl, temiz
            'afyonkarahisar': 75, # Orta yoğunluk
            'kutahya': 70,   # Sanayi, orta yoğunluk
            'usak': 75,      # Orta yoğunluk
            'manisa': 70,    # Sanayi, orta yoğunluk
            'aydin': 80,     # Ege, temiz
            'mugla': 85,     # Ege, çok temiz
            'denizli': 75,   # Orta yoğunluk
            'izmir': 80,     # Ege, temiz
            'balikesir': 80, # Ege, temiz
            'canakkale': 85, # Ege, çok temiz
            'tekirdag': 70,  # Trakya, orta yoğunluk
            'edirne': 80,    # Trakya, temiz
            'kirklareli': 85, # Trakya, temiz
            'sakarya': 65,   # Sanayi, orta yoğunluk
            'kocaeli': 60,   # Sanayi, yoğun
            'yalova': 75,    # Orta yoğunluk
            'bursa': 70,     # Sanayi, orta yoğunluk
            'eskisehir': 85, # Üniversite şehri, temiz
            'bilecik': 80,   # Orta yoğunluk
            'bolu': 85,      # Dağlık, temiz
            'duzce': 75,     # Orta yoğunluk
            'zonguldak': 55, # Kömür sanayi, yoğun
            'karabuk': 60,   # Demir-çelik, yoğun
            'bartin': 80,    # Karadeniz, temiz
            'kastamonu': 85, # Karadeniz, temiz
            'cankiri': 85,   # Orta yoğunluk
            'corum': 80,     # Orta yoğunluk
            'amasya': 80,    # Orta yoğunluk
            'tokat': 80,     # Orta yoğunluk
            'sivas': 85,     # Yüksek rakım, temiz
            'yozgat': 85,    # Yüksek rakım, temiz
            'nevsehir': 85,  # Kapadokya, temiz
            'nigde': 85,     # Yüksek rakım, temiz
            'aksaray': 80,   # Orta yoğunluk
            'kayseri': 80,   # Orta yoğunluk
            'kirsehir': 85,  # Orta yoğunluk
            'kirikkale': 70, # Sanayi, orta yoğunluk
            'ankara': 75,    # Başkent, orta yoğunluk
            'sinop': 90,     # Karadeniz, çok temiz
            'samsun': 80,    # Karadeniz, temiz
            'ordu': 85,      # Karadeniz, temiz
            'giresun': 85,   # Karadeniz, temiz
            'gumushane': 90, # Karadeniz, temiz
            'trabzon': 80,   # Karadeniz, orta yoğunluk
            'rize': 90,      # Karadeniz, çok temiz
            'artvin': 95,    # Karadeniz, en temiz
            'bayburt': 90,   # Yüksek rakım, temiz
            'erzurum': 90,   # Yüksek rakım, temiz
            'erzincan': 85,  # Yüksek rakım, temiz
            'tunceli': 90,   # Dağlık, temiz
            'bingol': 85,    # Yüksek rakım, temiz
            'mus': 85,       # Yüksek rakım, temiz
            'bitlis': 90,    # Dağlık, temiz
            'hakkari': 95,   # Dağlık, çok temiz
            'sirnak': 90,    # Dağlık, temiz
            'siirt': 85,     # Orta yoğunluk
            'mardin': 80,    # Orta yoğunluk
            'sanliurfa': 65, # Tarım, orta yoğunluk
            'kilis': 75,     # Orta yoğunluk
            'osmaniye': 70,  # Orta yoğunluk
            'kahramanmaras': 65, # Sanayi, orta yoğunluk
            'hatay': 70,     # Orta yoğunluk
            'adana': 60,     # Sanayi, tarım
            'mersin': 75,    # Liman, sanayi
            'antalya': 85,   # Turizm, temiz hava
            'burdur': 80,    # Orta yoğunluk
            'isparta': 85,   # Göl, temiz
            'afyonkarahisar': 75, # Orta yoğunluk
            'kutahya': 70,   # Sanayi, orta yoğunluk
            'usak': 75,      # Orta yoğunluk
            'manisa': 70,    # Sanayi, orta yoğunluk
            'aydin': 80,     # Ege, temiz
            'mugla': 85,     # Ege, çok temiz
            'denizli': 75,   # Orta yoğunluk
            'izmir': 80,     # Ege, temiz
            'balikesir': 80, # Ege, temiz
            'canakkale': 85, # Ege, çok temiz
            'tekirdag': 70,  # Trakya, orta yoğunluk
            'edirne': 80,    # Trakya, temiz
            'kirklareli': 85, # Trakya, temiz
            'sakarya': 65,   # Sanayi, orta yoğunluk
            'kocaeli': 60,   # Sanayi, yoğun
            'yalova': 75,    # Orta yoğunluk
            'bursa': 70,     # Sanayi, orta yoğunluk
            'eskisehir': 85, # Üniversite şehri, temiz
        }
        
        # Varsayılan şehir skoru
        self.default_city_score = 75

    def get_city_score(self, city):
        """Şehir bazlı hava kalitesi skorunu döndürür"""
        return self.city_air_quality.get(city, self.default_city_score)

    def calculate_score(self, temperature, humidity, co2_level, room_area, people_count, ventilation_status, city=None):
        """Hava kalitesi skorunu hesaplar (0-100 arası)"""
        
        # Şehir bazlı skor (0-20 puan)
        city_score = 0
        if city:
            city_score = (self.get_city_score(city) / 100) * 20
        
        # Sıcaklık skoru (0-20 puan)
        temp_score = 0
        if 18 <= temperature <= 24:
            temp_score = 20  # Optimal sıcaklık
        elif 16 <= temperature <= 26:
            temp_score = 15  # Kabul edilebilir
        elif 14 <= temperature <= 28:
            temp_score = 10  # Orta
        elif 12 <= temperature <= 30:
            temp_score = 5   # Düşük
        else:
            temp_score = 0   # Çok düşük
        
        # Nem skoru (0-20 puan)
        humidity_score = 0
        if 30 <= humidity <= 60:
            humidity_score = 20  # Optimal nem
        elif 25 <= humidity <= 70:
            humidity_score = 15  # Kabul edilebilir
        elif 20 <= humidity <= 80:
            humidity_score = 10  # Orta
        elif 15 <= humidity <= 85:
            humidity_score = 5   # Düşük
        else:
            humidity_score = 0   # Çok düşük
        
        # CO2 skoru (0-20 puan)
        co2_score = 0
        if co2_level <= 600:
            co2_score = 20  # Mükemmel
        elif co2_level <= 1000:
            co2_score = 15  # İyi
        elif co2_level <= 2000:
            co2_score = 10  # Orta
        elif co2_level <= 3000:
            co2_score = 5   # Düşük
        else:
            co2_score = 0   # Çok düşük
        
        # Ortam alanı ve kişi sayısı skoru (0-10 puan)
        space_per_person = room_area / people_count if people_count > 0 else 0
        space_score = 0
        if space_per_person >= 10:
            space_score = 10  # Yeterli alan
        elif space_per_person >= 7:
            space_score = 8   # Kabul edilebilir
        elif space_per_person >= 5:
            space_score = 6   # Orta
        elif space_per_person >= 3:
            space_score = 4   # Düşük
        else:
            space_score = 2   # Çok düşük
        
        # Havalandırma skoru (0-10 puan)
        ventilation_scores = {
            'excellent': 10,
            'good': 8,
            'fair': 6,
            'poor': 3,
            'none': 0
        }
        ventilation_score = ventilation_scores.get(ventilation_status, 5)
        
        # Toplam skor hesaplama
        total_score = city_score + temp_score + humidity_score + co2_score + space_score + ventilation_score
        
        # Skoru 0-100 arasında normalize et
        return max(0, min(100, round(total_score)))

# Global scorer instance
scorer = AirQualityScorer()

@app.route('/')
def index():
    """Ana sayfa"""
    form = AirQualityForm()
    return render_template('index.html', form=form)

@app.route('/calculate', methods=['POST'])
def calculate_air_quality():
    form = AirQualityForm()
    if form.validate_on_submit():
        # Hava kalitesi skorunu hesapla
        scorer = AirQualityScorer()
        score = scorer.calculate_score(
            form.temperature.data,
            form.humidity.data,
            form.co2_level.data,
            form.room_area.data,
            form.people_count.data,
            form.ventilation_status.data,
            form.city.data
        )
        
        # Şehir bilgisini al
        city_name = dict(form.city.choices).get(form.city.data, 'Bilinmeyen')
        city_score = scorer.get_city_score(form.city.data)
        
        # Veritabanına kaydet
        record = AirQualityRecord(
            temperature=form.temperature.data,
            humidity=form.humidity.data,
            co2_level=form.co2_level.data,
            room_area=form.room_area.data,
            people_count=form.people_count.data,
            ventilation_status=form.ventilation_status.data,
            location=form.location.data,
            city=form.city.data,
            air_quality_score=score,
            timestamp=datetime.now()
        )
        
        db.session.add(record)
        db.session.commit()
        
        return render_template('result.html', 
                             score=score, 
                             form_data=form.data,
                             city_name=city_name,
                             city_score=city_score)
    
    return render_template('index.html', form=form)

@app.route('/history')
def history():
    """Geçmiş kayıtları göster"""
    records = AirQualityRecord.query.order_by(AirQualityRecord.timestamp.desc()).limit(20).all()
    return render_template('history.html', records=records)

@app.route('/api/chart-data/weekly')
def weekly_chart_data():
    """Haftalık grafik verisi"""
    try:
        # Son 7 günün verilerini al
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        records = AirQualityRecord.query.filter(
            AirQualityRecord.timestamp >= start_date,
            AirQualityRecord.timestamp <= end_date
        ).order_by(AirQualityRecord.timestamp.asc()).all()
        
        # Günlük ortalamaları hesapla
        daily_data = {}
        for record in records:
            date_key = record.timestamp.strftime('%Y-%m-%d')
            if date_key not in daily_data:
                daily_data[date_key] = {'scores': [], 'count': 0}
            daily_data[date_key]['scores'].append(record.air_quality_score)
            daily_data[date_key]['count'] += 1
        
        # Ortalama skorları hesapla
        chart_data = []
        for i in range(7):
            date = (end_date - timedelta(days=6-i)).strftime('%Y-%m-%d')
            if date in daily_data:
                avg_score = sum(daily_data[date]['scores']) / len(daily_data[date]['scores'])
                chart_data.append({
                    'date': (end_date - timedelta(days=6-i)).strftime('%d.%m'),
                    'score': round(avg_score, 1),
                    'count': daily_data[date]['count']
                })
            else:
                chart_data.append({
                    'date': (end_date - timedelta(days=6-i)).strftime('%d.%m'),
                    'score': 0,
                    'count': 0
                })
        
        return jsonify({
            'success': True,
            'data': chart_data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/chart-data/monthly')
def monthly_chart_data():
    """Aylık grafik verisi"""
    try:
        # Son 30 günün verilerini al
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        records = AirQualityRecord.query.filter(
            AirQualityRecord.timestamp >= start_date,
            AirQualityRecord.timestamp <= end_date
        ).order_by(AirQualityRecord.timestamp.asc()).all()
        
        # Haftalık ortalamaları hesapla
        weekly_data = {}
        for record in records:
            # Hafta numarasını hesapla
            week_start = record.timestamp - timedelta(days=record.timestamp.weekday())
            week_key = week_start.strftime('%Y-%W')
            
            if week_key not in weekly_data:
                weekly_data[week_key] = {'scores': [], 'count': 0, 'week_start': week_start}
            weekly_data[week_key]['scores'].append(record.air_quality_score)
            weekly_data[week_key]['count'] += 1
        
        # Haftalık ortalama skorları hesapla
        chart_data = []
        for i in range(4):  # Son 4 hafta
            week_date = end_date - timedelta(weeks=3-i)
            week_start = week_date - timedelta(days=week_date.weekday())
            week_key = week_start.strftime('%Y-%W')
            
            if week_key in weekly_data:
                avg_score = sum(weekly_data[week_key]['scores']) / len(weekly_data[week_key]['scores'])
                chart_data.append({
                    'week': f"Hafta {i+1}",
                    'score': round(avg_score, 1),
                    'count': weekly_data[week_key]['count'],
                    'start_date': week_start.strftime('%d.%m')
                })
            else:
                chart_data.append({
                    'week': f"Hafta {i+1}",
                    'score': 0,
                    'count': 0,
                    'start_date': week_start.strftime('%d.%m')
                })
        
        return jsonify({
            'success': True,
            'data': chart_data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """API endpoint for air quality calculation"""
    try:
        data = request.get_json()
        
        score = scorer.calculate_score(
            float(data['temperature']),
            float(data['humidity']),
            float(data['co2_level']),
            float(data['room_area']),
            int(data['people_count']),
            data['ventilation_status']
        )
        
        return jsonify({
            'success': True,
            'air_quality_score': score,
            'score_level': get_score_level(score)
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

@app.route('/api/city-air-quality')
def city_air_quality():
    """Türkiye şehirlerinin hava kalitesi verilerini döndürür"""
    try:
        scorer = AirQualityScorer()
        
        # Tüm şehirlerin hava kalitesi skorlarını al
        cities_data = []
        for city_code, city_name in AirQualityForm.city.choices:
            if city_code != 'diger':  # Diğer seçeneğini hariç tut
                city_score = scorer.get_city_score(city_code)
                
                # Skor seviyesine göre renk belirle
                if city_score >= 80:
                    color = '#28a745'  # Yeşil - Temiz
                    level = 'Temiz'
                elif city_score >= 70:
                    color = '#17a2b8'  # Mavi - İyi
                    level = 'İyi'
                elif city_score >= 60:
                    color = '#ffc107'  # Sarı - Orta
                    level = 'Orta'
                else:
                    color = '#dc3545'  # Kırmızı - Kötü
                    level = 'Kötü'
                
                cities_data.append({
                    'city_code': city_code,
                    'city_name': city_name,
                    'score': city_score,
                    'color': color,
                    'level': level
                })
        
        return jsonify({
            'success': True,
            'cities': cities_data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/about')
def about():
    """Hakkında sayfası"""
    return render_template('about.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)

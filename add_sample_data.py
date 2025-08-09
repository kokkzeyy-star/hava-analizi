#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI modelini eğitmek için örnek veri ekleme scripti
"""

from app import app, db, AirQualityRecord
from datetime import datetime, timedelta
import random

def add_sample_data():
    """Örnek hava kalitesi verileri ekler"""
    
    # Örnek veri setleri (gerçekçi değerler)
    sample_data = [
        # Mükemmel hava kalitesi örnekleri
        {'temp': 22, 'humidity': 45, 'co2': 380, 'area': 30, 'people': 2},
        {'temp': 21, 'humidity': 50, 'co2': 350, 'area': 25, 'people': 1},
        {'temp': 23, 'humidity': 55, 'co2': 420, 'area': 40, 'people': 3},
        {'temp': 20, 'humidity': 40, 'co2': 300, 'area': 35, 'people': 2},
        {'temp': 24, 'humidity': 48, 'co2': 450, 'area': 50, 'people': 4},
        
        # İyi hava kalitesi örnekleri
        {'temp': 25, 'humidity': 65, 'co2': 580, 'area': 20, 'people': 3},
        {'temp': 19, 'humidity': 35, 'co2': 520, 'area': 28, 'people': 2},
        {'temp': 26, 'humidity': 70, 'co2': 650, 'area': 45, 'people': 5},
        {'temp': 18, 'humidity': 30, 'co2': 480, 'area': 22, 'people': 2},
        {'temp': 27, 'humidity': 75, 'co2': 720, 'area': 38, 'people': 4},
        
        # Orta hava kalitesi örnekleri
        {'temp': 28, 'humidity': 80, 'co2': 1200, 'area': 15, 'people': 4},
        {'temp': 17, 'humidity': 25, 'co2': 1100, 'area': 18, 'people': 3},
        {'temp': 29, 'humidity': 85, 'co2': 1500, 'area': 12, 'people': 5},
        {'temp': 16, 'humidity': 20, 'co2': 1300, 'area': 16, 'people': 4},
        {'temp': 30, 'humidity': 90, 'co2': 1800, 'area': 10, 'people': 6},
        
        # Kötü hava kalitesi örnekleri
        {'temp': 31, 'humidity': 95, 'co2': 2500, 'area': 8, 'people': 6},
        {'temp': 15, 'humidity': 15, 'co2': 2200, 'area': 12, 'people': 5},
        {'temp': 32, 'humidity': 98, 'co2': 3000, 'area': 6, 'people': 7},
        {'temp': 14, 'humidity': 10, 'co2': 2800, 'area': 10, 'people': 6},
        {'temp': 33, 'humidity': 99, 'co2': 3500, 'area': 5, 'people': 8},
        
        # Çok kötü hava kalitesi örnekleri
        {'temp': 34, 'humidity': 100, 'co2': 4000, 'area': 4, 'people': 8},
        {'temp': 13, 'humidity': 5, 'co2': 3800, 'area': 8, 'people': 7},
        {'temp': 35, 'humidity': 100, 'co2': 4500, 'area': 3, 'people': 9},
        {'temp': 12, 'humidity': 2, 'co2': 4200, 'area': 6, 'people': 8},
        {'temp': 36, 'humidity': 100, 'co2': 5000, 'area': 2, 'people': 10},
    ]
    
    # Mevcut kayıtları kontrol et
    existing_count = AirQualityRecord.query.count()
    print(f"Mevcut kayıt sayısı: {existing_count}")
    
    if existing_count >= 25:
        print("Yeterli veri zaten mevcut!")
        return
    
    # Yeni kayıtlar ekle
    new_records = []
    base_time = datetime.now() - timedelta(days=30)  # Son 30 gün
    
    for i, data in enumerate(sample_data):
        # Zaman damgası ekle (son 30 gün içinde rastgele)
        random_days = random.randint(0, 30)
        random_hours = random.randint(0, 23)
        random_minutes = random.randint(0, 59)
        
        timestamp = base_time + timedelta(
            days=random_days,
            hours=random_hours,
            minutes=random_minutes
        )
        
        # Basit skor hesaplama (AI modeli için)
        temp_score = 0
        if 20 <= data['temp'] <= 23:
            temp_score = 25
        elif 18 <= data['temp'] <= 25:
            temp_score = 20
        elif 16 <= data['temp'] <= 27:
            temp_score = 15
        elif 14 <= data['temp'] <= 29:
            temp_score = 10
        else:
            temp_score = 5
        
        humidity_score = 0
        if 40 <= data['humidity'] <= 60:
            humidity_score = 25
        elif 35 <= data['humidity'] <= 65:
            humidity_score = 20
        elif 30 <= data['humidity'] <= 70:
            humidity_score = 15
        elif 25 <= data['humidity'] <= 75:
            humidity_score = 10
        else:
            humidity_score = 5
        
        co2_score = 0
        if data['co2'] <= 400:
            co2_score = 25
        elif data['co2'] <= 600:
            co2_score = 20
        elif data['co2'] <= 1000:
            co2_score = 15
        elif data['co2'] <= 2000:
            co2_score = 10
        else:
            co2_score = 5
        
        space_per_person = data['area'] / data['people']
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
        
        # Yeni kayıt oluştur
        record = AirQualityRecord(
            temperature=data['temp'],
            humidity=data['humidity'],
            co2_level=data['co2'],
            room_area=data['area'],
            people_count=data['people'],
            air_quality_score=total_score,
            timestamp=timestamp
        )
        
        new_records.append(record)
    
    # Veritabanına ekle
    try:
        db.session.add_all(new_records)
        db.session.commit()
        print(f"{len(new_records)} yeni kayıt başarıyla eklendi!")
        print(f"Toplam kayıt sayısı: {AirQualityRecord.query.count()}")
        
    except Exception as e:
        print(f"Hata: {e}")
        db.session.rollback()

if __name__ == '__main__':
    with app.app_context():
        add_sample_data()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Sample data generator for SmartAirScore
"""

from app import app, db, AirQualityRecord, AirQualityScorer
from datetime import datetime, timedelta
import random

def add_sample_data():
    """Add sample air quality records for testing charts"""
    
    with app.app_context():
        # Check if data already exists
        if AirQualityRecord.query.count() > 0:
            print("Sample data already exists. Skipping...")
            return
        
        scorer = AirQualityScorer()
        
        # Generate sample data for the last 30 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        locations = ['Ev', 'Ofis', 'Sınıf', 'Toplantı Odası', 'Kütüphane']
        ventilation_statuses = ['excellent', 'good', 'fair', 'poor', 'none']
        
        records_created = 0
        
        for i in range(30):
            # Generate date for this record
            record_date = start_date + timedelta(days=i)
            
            # Generate 1-3 records per day
            daily_records = random.randint(1, 3)
            
            for j in range(daily_records):
                # Generate random but realistic values
                temperature = round(random.uniform(18, 28), 1)
                humidity = round(random.uniform(30, 70), 1)
                co2_level = round(random.uniform(400, 1500), 0)
                room_area = round(random.uniform(10, 100), 1)
                people_count = random.randint(1, 20)
                ventilation_status = random.choice(ventilation_statuses)
                location = random.choice(locations)
                
                # Calculate air quality score
                score = scorer.calculate_score(
                    temperature, humidity, co2_level, 
                    room_area, people_count, ventilation_status
                )
                
                # Create record with timestamp
                timestamp = record_date + timedelta(
                    hours=random.randint(8, 18),
                    minutes=random.randint(0, 59)
                )
                
                record = AirQualityRecord(
                    temperature=temperature,
                    humidity=humidity,
                    co2_level=co2_level,
                    room_area=room_area,
                    people_count=people_count,
                    ventilation_status=ventilation_status,
                    location=location,
                    air_quality_score=score,
                    timestamp=timestamp
                )
                
                db.session.add(record)
                records_created += 1
        
        # Commit all records
        db.session.commit()
        print(f"✅ {records_created} sample records created successfully!")
        print(f"📊 Data spans from {start_date.strftime('%d.%m.%Y')} to {end_date.strftime('%d.%m.%Y')}")

if __name__ == '__main__':
    add_sample_data()

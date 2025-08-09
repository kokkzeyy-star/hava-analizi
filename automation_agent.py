#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Basit Otomasyon Agent Sistemi
Hava kalitesi analizi için otomatik görevler yürütür
"""

import threading
import time
import random
from datetime import datetime, timedelta
from typing import List, Dict, Any
import logging

# Logging ayarları
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Task:
    """Basit görev sınıfı"""
    def __init__(self, name: str, action: callable, interval: int = 60, enabled: bool = True):
        self.name = name
        self.action = action
        self.interval = interval  # saniye
        self.enabled = enabled
        self.last_run = None
        self.run_count = 0
        self.status = "ready"
    
    def should_run(self) -> bool:
        """Görevin çalışması gerekip gerekmediğini kontrol eder"""
        if not self.enabled:
            return False
        
        if self.last_run is None:
            return True
        
        return (datetime.now() - self.last_run).total_seconds() >= self.interval
    
    def execute(self):
        """Görevi çalıştırır"""
        try:
            self.status = "running"
            logger.info(f"Agent görevi başlatılıyor: {self.name}")
            
            result = self.action()
            
            self.last_run = datetime.now()
            self.run_count += 1
            self.status = "completed"
            
            logger.info(f"Agent görevi tamamlandı: {self.name} (Çalışma #{self.run_count})")
            return result
            
        except Exception as e:
            self.status = "error"
            logger.error(f"Agent görevi hatası {self.name}: {str(e)}")
            return None

class AutomationAgent:
    """Basit otomasyon agent sistemi"""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.running = False
        self.thread = None
        self.app = None  # Flask app referansı
        self.db = None   # Database referansı
        
    def set_app_context(self, app, db):
        """Flask app ve database referanslarını ayarlar"""
        self.app = app
        self.db = db
    
    def add_task(self, task: Task):
        """Yeni görev ekler"""
        self.tasks.append(task)
        logger.info(f"Yeni agent görevi eklendi: {task.name}")
    
    def remove_task(self, task_name: str):
        """Görev kaldırır"""
        self.tasks = [t for t in self.tasks if t.name != task_name]
        logger.info(f"Agent görevi kaldırıldı: {task_name}")
    
    def enable_task(self, task_name: str):
        """Görevi aktif eder"""
        for task in self.tasks:
            if task.name == task_name:
                task.enabled = True
                logger.info(f"Agent görevi aktif edildi: {task_name}")
                break
    
    def disable_task(self, task_name: str):
        """Görevi devre dışı bırakır"""
        for task in self.tasks:
            if task.name == task_name:
                task.enabled = False
                logger.info(f"Agent görevi devre dışı bırakıldı: {task_name}")
                break
    
    def get_task_status(self) -> List[Dict[str, Any]]:
        """Tüm görevlerin durumunu döndürür"""
        status_list = []
        for task in self.tasks:
            status_list.append({
                'name': task.name,
                'enabled': task.enabled,
                'status': task.status,
                'interval': task.interval,
                'run_count': task.run_count,
                'last_run': task.last_run.isoformat() if task.last_run else None,
                'next_run': (task.last_run + timedelta(seconds=task.interval)).isoformat() if task.last_run else "Hemen"
            })
        return status_list
    
    def start(self):
        """Agent'ı başlatır"""
        if self.running:
            logger.warning("Agent zaten çalışıyor!")
            return
        
        self.running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        logger.info("Otomasyon Agent başlatıldı!")
    
    def stop(self):
        """Agent'ı durdurur"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=5)
        logger.info("Otomasyon Agent durduruldu!")
    
    def _run_loop(self):
        """Ana döngü - görevleri kontrol eder ve çalıştırır"""
        while self.running:
            try:
                for task in self.tasks:
                    if task.should_run():
                        # Flask app context'i içinde çalıştır
                        if self.app:
                            with self.app.app_context():
                                task.execute()
                        else:
                            task.execute()
                
                # 10 saniye bekle
                time.sleep(10)
                
            except Exception as e:
                logger.error(f"Agent döngü hatası: {str(e)}")
                time.sleep(30)  # Hata durumunda biraz daha bekle

# Otomatik görev fonksiyonları
def auto_generate_sample_data():
    """Otomatik örnek veri üretir"""
    from app import db, AirQualityRecord
    
    # Rastgele ama gerçekçi değerler
    temp = round(random.uniform(18, 28), 1)
    humidity = round(random.uniform(30, 70), 1)
    co2 = random.randint(350, 1200)
    area = round(random.uniform(15, 50), 1)
    people = random.randint(1, 6)
    
    # Basit skor hesaplama
    score = 0
    if 20 <= temp <= 24: score += 25
    elif 18 <= temp <= 26: score += 20
    else: score += 10
    
    if 40 <= humidity <= 60: score += 25
    elif 35 <= humidity <= 65: score += 20
    else: score += 10
    
    if co2 <= 600: score += 25
    elif co2 <= 1000: score += 20
    else: score += 10
    
    space_per_person = area / people
    if space_per_person >= 10: score += 25
    elif space_per_person >= 7: score += 20
    else: score += 10
    
    # Veritabanına kaydet
    record = AirQualityRecord(
        temperature=temp,
        humidity=humidity,
        co2_level=co2,
        room_area=area,
        people_count=people,
        air_quality_score=score,
        timestamp=datetime.now()
    )
    
    db.session.add(record)
    db.session.commit()
    
    logger.info(f"Otomatik veri oluşturuldu: Skor={score}, Sıcaklık={temp}°C")
    return {"status": "success", "score": score}

def auto_train_model_if_needed():
    """Yeterli veri varsa AI modelini otomatik eğitir"""
    from app import db, AirQualityRecord, ai_analyzer
    
    # Kayıt sayısını kontrol et
    record_count = AirQualityRecord.query.count()
    
    if record_count >= 15 and not ai_analyzer.is_trained:
        # Modeli eğit
        records = AirQualityRecord.query.all()
        success = ai_analyzer.train_model(records)
        
        if success:
            logger.info(f"AI modeli otomatik eğitildi! {record_count} kayıt kullanıldı.")
            return {"status": "trained", "record_count": record_count}
        else:
            logger.warning("AI modeli eğitimi başarısız!")
            return {"status": "failed"}
    
    return {"status": "not_needed", "record_count": record_count}

def auto_cleanup_old_records():
    """Eski kayıtları temizler (30 günden eski)"""
    from app import db, AirQualityRecord
    
    cutoff_date = datetime.now() - timedelta(days=30)
    old_records = AirQualityRecord.query.filter(AirQualityRecord.timestamp < cutoff_date).all()
    
    if old_records:
        for record in old_records:
            db.session.delete(record)
        db.session.commit()
        
        logger.info(f"{len(old_records)} eski kayıt temizlendi")
        return {"status": "cleaned", "count": len(old_records)}
    
    return {"status": "no_cleanup_needed"}

def auto_health_check():
    """Sistem sağlık kontrolü"""
    from app import db, AirQualityRecord, ai_analyzer
    
    try:
        # Veritabanı bağlantısını test et
        record_count = AirQualityRecord.query.count()
        
        # AI model durumunu kontrol et
        model_status = ai_analyzer.get_model_status()
        
        health_info = {
            "database": "OK",
            "record_count": record_count,
            "ai_model": "Trained" if model_status['is_trained'] else "Not Trained",
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Sistem sağlık kontrolü: {record_count} kayıt, AI: {health_info['ai_model']}")
        return health_info
        
    except Exception as e:
        logger.error(f"Sağlık kontrolü hatası: {str(e)}")
        return {"status": "error", "message": str(e)}

# Global agent instance
automation_agent = AutomationAgent()

def setup_default_tasks():
    """Varsayılan görevleri kurar"""
    
    # Otomatik veri üretimi (5 dakikada bir)
    data_task = Task(
        name="auto_data_generation",
        action=auto_generate_sample_data,
        interval=300,  # 5 dakika
        enabled=False  # Başlangıçta kapalı
    )
    automation_agent.add_task(data_task)
    
    # Otomatik model eğitimi (10 dakikada bir kontrol)
    train_task = Task(
        name="auto_model_training",
        action=auto_train_model_if_needed,
        interval=600,  # 10 dakika
        enabled=True
    )
    automation_agent.add_task(train_task)
    
    # Eski kayıt temizleme (günde bir)
    cleanup_task = Task(
        name="auto_cleanup",
        action=auto_cleanup_old_records,
        interval=86400,  # 24 saat
        enabled=True
    )
    automation_agent.add_task(cleanup_task)
    
    # Sistem sağlık kontrolü (2 dakikada bir)
    health_task = Task(
        name="health_check",
        action=auto_health_check,
        interval=120,  # 2 dakika
        enabled=True
    )
    automation_agent.add_task(health_task)

if __name__ == "__main__":
    # Test için
    setup_default_tasks()
    automation_agent.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        automation_agent.stop()
        print("Agent durduruldu!")

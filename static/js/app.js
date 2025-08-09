// Havalandırma Hesaplayıcısı Web Uygulaması JavaScript

// DOM elementlerini seç
const havaKalitesiForm = document.getElementById('hava-kalitesi-form');
const havaKalitesiSonuc = document.getElementById('hava-kalitesi-sonuc');
const baslangicMesaji = document.getElementById('baslangic-mesaji');
const aiStatus = document.getElementById('ai-status');
const trainAiBtn = document.getElementById('train-ai-btn');

// Alert gösterme fonksiyonu
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container');
    const alertId = 'alert-' + Date.now();
    
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'danger' ? 'exclamation-triangle' : type === 'warning' ? 'exclamation-triangle' : 'info-circle'} me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    alertContainer.insertAdjacentHTML('beforeend', alertHtml);
    
    // 5 saniye sonra otomatik kapat
    setTimeout(() => {
        const alert = document.getElementById(alertId);
        if (alert) {
            alert.remove();
        }
    }, 5000);
}

// Hava Kalitesi Hesaplama
havaKalitesiForm.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const temperature = parseFloat(document.getElementById('temperature').value);
    const humidity = parseFloat(document.getElementById('humidity').value);
    const co2Level = parseFloat(document.getElementById('co2_level').value);
    const roomArea = parseFloat(document.getElementById('room_area').value);
    const peopleCount = parseInt(document.getElementById('people_count').value);
    
    if (isNaN(temperature) || isNaN(humidity) || isNaN(co2Level) || isNaN(roomArea) || isNaN(peopleCount)) {
        showAlert('Lütfen geçerli sayısal değerler girin!', 'danger');
        return;
    }

    // Loading göster
    const button = havaKalitesiForm.querySelector('button[type="submit"]');
    const originalText = button.innerHTML;
    button.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>AI Analiz Ediyor...';
    button.disabled = true;

    // API çağrısı
    fetch('/api/hava-kalitesi', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            temperature: temperature,
            humidity: humidity,
            co2_level: co2Level,
            room_area: roomArea,
            people_count: peopleCount
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Sonuçları göster
            displayResults(data);
            showAlert('Hava kalitesi analizi başarıyla tamamlandı!', 'success');
        } else {
            showAlert('Hata: ' + data.error, 'danger');
        }
    })
    .catch(error => {
        showAlert('Bağlantı hatası: ' + error.message, 'danger');
    })
    .finally(() => {
        // Button'u eski haline getir
        button.innerHTML = originalText;
        button.disabled = false;
    });
});

// Sonuçları gösterme fonksiyonu
function displayResults(data) {
    // Başlangıç mesajını gizle
    baslangicMesaji.style.display = 'none';
    
    // AI ve geleneksel skorları göster
    document.getElementById('ai-skor').textContent = data.ai_score;
    document.getElementById('geleneksel-skor').textContent = data.traditional_score;
    
    // Durum badge'ini güncelle (AI skoruna göre)
    const durumBadge = document.getElementById('durum-badge');
    durumBadge.textContent = data.score_level;
    durumBadge.className = 'badge fs-6';
    
    if (data.ai_score >= 80) {
        durumBadge.classList.add('bg-success');
    } else if (data.ai_score >= 60) {
        durumBadge.classList.add('bg-primary');
    } else if (data.ai_score >= 40) {
        durumBadge.classList.add('bg-warning');
    } else {
        durumBadge.classList.add('bg-danger');
    }
    
    // Detaylı bilgileri göster
    displayDetailedInfo(data.details);
    
    // AI önerilerini göster
    displayAIRecommendations(data.recommendations);
    
    // Sonuç panelini göster
    havaKalitesiSonuc.style.display = 'block';
}

// Detaylı bilgileri gösterme
function displayDetailedInfo(details) {
    const detayContainer = document.getElementById('detay-bilgiler');
    
    const detayHtml = `
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">${details.temperature}°C</div>
                    <small class="text-muted">Sıcaklık</small>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">%${details.humidity}</div>
                    <small class="text-muted">Nem</small>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">${details.co2_level} PPM</div>
                    <small class="text-muted">CO₂</small>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">${details.room_area} m²</div>
                    <small class="text-muted">Alan</small>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">${details.people_count}</div>
                    <small class="text-muted">Kişi</small>
                </div>
            </div>
        </div>
        <div class="col-md-4 mb-2">
            <div class="card bg-light">
                <div class="card-body text-center p-2">
                    <div class="text-primary fw-bold">${details.space_per_person} m²/kişi</div>
                    <small class="text-muted">Kişi Başı Alan</small>
                </div>
            </div>
        </div>
    `;
    
    detayContainer.innerHTML = detayHtml;
}

// AI önerilerini gösterme
function displayAIRecommendations(recommendations) {
    const onerilerContainer = document.getElementById('ai-oneriler');
    
    if (recommendations.length === 0) {
        onerilerContainer.innerHTML = `
            <div class="alert alert-info">
                <i class="fas fa-info-circle me-2"></i>
                Bu hava kalitesi için özel öneri bulunmuyor.
            </div>
        `;
        return;
    }
    
    let onerilerHtml = '';
    
    recommendations.forEach((rec, index) => {
        const alertClass = `alert-${rec.type}`;
        const iconClass = getIconClass(rec.type);
        
        onerilerHtml += `
            <div class="alert ${alertClass} mb-2" role="alert">
                <div class="d-flex align-items-start">
                    <div class="me-2 fs-4">${rec.icon}</div>
                    <div class="flex-grow-1">
                        <h6 class="alert-heading mb-1">${rec.title}</h6>
                        <p class="mb-0 small">${rec.message}</p>
                    </div>
                </div>
            </div>
        `;
    });
    
    onerilerContainer.innerHTML = onerilerHtml;
}

// Alert tipine göre icon class'ı
function getIconClass(type) {
    switch(type) {
        case 'success': return 'fas fa-check-circle';
        case 'danger': return 'fas fa-exclamation-triangle';
        case 'warning': return 'fas fa-exclamation-triangle';
        case 'info': return 'fas fa-info-circle';
        default: return 'fas fa-info-circle';
    }
}

// AI durumunu kontrol et
function checkAIStatus() {
    fetch('/api/ai-status')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const status = data.model_status;
                if (status.is_trained) {
                    aiStatus.innerHTML = `<i class="fas fa-robot me-1"></i>AI Durumu: ${status.model_type} (Eğitildi)`;
                    aiStatus.className = 'text-light';
                    trainAiBtn.style.display = 'none';
                } else {
                    aiStatus.innerHTML = `<i class="fas fa-robot me-1"></i>AI Durumu: ${status.model_type} (Eğitilmedi)`;
                    aiStatus.className = 'text-warning';
                    trainAiBtn.style.display = 'inline-block';
                }
            }
        })
        .catch(error => {
            aiStatus.innerHTML = '<i class="fas fa-exclamation-triangle me-1"></i>AI Durumu: Hata';
            aiStatus.className = 'text-danger';
        });
}

// AI modelini eğit
function trainAIModel() {
    trainAiBtn.disabled = true;
    trainAiBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Eğitiliyor...';
    
    fetch('/api/ai-train', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert(data.message, 'success');
            checkAIStatus(); // Durumu güncelle
        } else {
            showAlert('AI eğitimi başarısız: ' + data.error, 'danger');
        }
    })
    .catch(error => {
        showAlert('AI eğitimi sırasında hata: ' + error.message, 'danger');
    })
    .finally(() => {
        trainAiBtn.disabled = false;
        trainAiBtn.innerHTML = '<i class="fas fa-brain me-1"></i>AI Modelini Eğit';
    });
}

// Event listener'ları ekle
trainAiBtn.addEventListener('click', trainAIModel);

// Agent kontrol elementleri
const startAgentBtn = document.getElementById('start-agent-btn');
const stopAgentBtn = document.getElementById('stop-agent-btn');
const refreshAgentBtn = document.getElementById('refresh-agent-btn');
const agentModal = document.getElementById('agentModal');

if (startAgentBtn) startAgentBtn.addEventListener('click', startAgent);
if (stopAgentBtn) stopAgentBtn.addEventListener('click', stopAgent);
if (refreshAgentBtn) refreshAgentBtn.addEventListener('click', loadAgentStatus);

// Agent kontrol fonksiyonları
function loadAgentStatus() {
    fetch('/api/agent/status')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                updateAgentUI(data);
            } else {
                showAlert('Agent durumu alınamadı!', 'danger');
            }
        })
        .catch(error => {
            console.error('Agent status error:', error);
            showAlert('Agent durumu kontrol edilirken hata oluştu!', 'danger');
        });
}

function updateAgentUI(data) {
    const statusBadge = document.getElementById('agent-status-badge');
    const statusText = document.getElementById('agent-status-text');
    const tasksContainer = document.getElementById('agent-tasks');
    
    // Agent durumu
    if (data.running) {
        statusBadge.textContent = 'Çalışıyor';
        statusBadge.className = 'badge fs-6 bg-success';
        statusText.textContent = 'Otomasyon agent aktif ve görevleri yürütüyor.';
        startAgentBtn.disabled = true;
        stopAgentBtn.disabled = false;
    } else {
        statusBadge.textContent = 'Durduruldu';
        statusBadge.className = 'badge fs-6 bg-danger';
        statusText.textContent = 'Otomasyon agent şu anda çalışmıyor.';
        startAgentBtn.disabled = false;
        stopAgentBtn.disabled = true;
    }
    
    // Görevler
    if (data.tasks && data.tasks.length > 0) {
        let tasksHtml = '';
        data.tasks.forEach(task => {
            const statusClass = task.enabled ? (task.status === 'running' ? 'success' : 'primary') : 'secondary';
            const statusIcon = task.enabled ? '✅' : '⏸️';
            
            tasksHtml += `
                <div class="card mb-2">
                    <div class="card-body py-2">
                        <div class="row align-items-center">
                            <div class="col-md-6">
                                <h6 class="mb-1">
                                    ${statusIcon} ${getTaskDisplayName(task.name)}
                                </h6>
                                <small class="text-muted">
                                    Durum: <span class="badge badge-sm bg-${statusClass}">${getTaskStatusText(task.status)}</span>
                                </small>
                            </div>
                            <div class="col-md-3">
                                <small class="text-muted">
                                    Çalışma: ${task.run_count} kez<br>
                                    Aralık: ${Math.round(task.interval/60)} dk
                                </small>
                            </div>
                            <div class="col-md-3">
                                <div class="btn-group btn-group-sm" role="group">
                                    <button class="btn btn-outline-success" onclick="toggleTask('${task.name}', true)" ${task.enabled ? 'disabled' : ''}>
                                        <i class="fas fa-play"></i>
                                    </button>
                                    <button class="btn btn-outline-danger" onclick="toggleTask('${task.name}', false)" ${!task.enabled ? 'disabled' : ''}>
                                        <i class="fas fa-pause"></i>
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        });
        tasksContainer.innerHTML = tasksHtml;
    } else {
        tasksContainer.innerHTML = '<p class="text-muted">Henüz görev tanımlanmamış.</p>';
    }
}

function getTaskDisplayName(taskName) {
    const names = {
        'auto_data_generation': '🔄 Otomatik Veri Üretimi',
        'auto_model_training': '🧠 Otomatik AI Eğitimi', 
        'auto_cleanup': '🗑️ Eski Kayıt Temizleme',
        'health_check': '❤️ Sistem Sağlık Kontrolü'
    };
    return names[taskName] || taskName;
}

function getTaskStatusText(status) {
    const texts = {
        'ready': 'Hazır',
        'running': 'Çalışıyor',
        'completed': 'Tamamlandı',
        'error': 'Hata'
    };
    return texts[status] || status;
}

function startAgent() {
    startAgentBtn.disabled = true;
    startAgentBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Başlatılıyor...';
    
    fetch('/api/agent/start', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert(data.message, 'success');
            loadAgentStatus();
        } else {
            showAlert('Agent başlatılamadı: ' + data.message, 'danger');
        }
    })
    .catch(error => {
        showAlert('Agent başlatılırken hata: ' + error.message, 'danger');
    })
    .finally(() => {
        startAgentBtn.disabled = false;
        startAgentBtn.innerHTML = '<i class="fas fa-play me-1"></i>Başlat';
    });
}

function stopAgent() {
    stopAgentBtn.disabled = true;
    stopAgentBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Durduruluyor...';
    
    fetch('/api/agent/stop', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert(data.message, 'success');
            loadAgentStatus();
        } else {
            showAlert('Agent durdurulamadı: ' + data.message, 'danger');
        }
    })
    .catch(error => {
        showAlert('Agent durdurulurken hata: ' + error.message, 'danger');
    })
    .finally(() => {
        stopAgentBtn.disabled = false;
        stopAgentBtn.innerHTML = '<i class="fas fa-stop me-1"></i>Durdur';
    });
}

function toggleTask(taskName, enable) {
    const action = enable ? 'enable' : 'disable';
    
    fetch(`/api/agent/task/${taskName}/${action}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert(data.message, 'success');
            loadAgentStatus();
        } else {
            showAlert('Görev durumu değiştirilemedi: ' + data.message, 'danger');
        }
    })
    .catch(error => {
        showAlert('Görev durumu değiştirilirken hata: ' + error.message, 'danger');
    });
}

// Modal açıldığında agent durumunu yükle
if (agentModal) {
    agentModal.addEventListener('shown.bs.modal', function () {
        loadAgentStatus();
    });
}

// Sayfa yüklendiğinde
document.addEventListener('DOMContentLoaded', function() {
    // AI durumunu kontrol et
    checkAIStatus();
    
    // Form reset edildiğinde başlangıç mesajını göster
    havaKalitesiForm.addEventListener('reset', function() {
        havaKalitesiSonuc.style.display = 'none';
        baslangicMesaji.style.display = 'block';
    });
});

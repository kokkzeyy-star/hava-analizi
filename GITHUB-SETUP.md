# 🚀 GitHub Repository Kurulum Rehberi

Projenizi GitHub'a yüklemek için adım adım rehber.

## 1. GitHub Repository Oluşturma

1. **GitHub'a giriş yapın**: https://github.com
2. **New Repository** butonuna tıklayın
3. **Repository bilgileri**:
   - Repository name: `ai-hava-kalitesi-analizoru`
   - Description: `🤖 Scikit-learn tabanlı AI ile hava kalitesi analizi`
   - Public/Private seçin
   - ✅ Add a README file (işaretlemeyin - zaten var)
   - ✅ Add .gitignore (işaretlemeyin - zaten var)
   - ✅ Choose a license: MIT (işaretlemeyin - zaten var)

## 2. Yerel Git Kurulumu

```bash
# Git repository başlat
git init

# Dosyaları ekle
git add .

# İlk commit
git commit -m "🎉 İlk commit: AI destekli hava kalitesi analizörü"

# GitHub repository'yi bağla (YOUR_USERNAME yerine kendi kullanıcı adınız)
git remote add origin https://github.com/YOUR_USERNAME/ai-hava-kalitesi-analizoru.git

# Ana branch'i main olarak ayarla
git branch -M main

# GitHub'a yükle
git push -u origin main
```

## 3. README Güncelleme

GitHub'da repository oluşturduktan sonra:

1. `README-GITHUB.md` dosyasını `README.md` olarak kopyalayın
2. İçindeki `USERNAME` kısımlarını kendi GitHub kullanıcı adınızla değiştirin

```bash
# README'yi güncelle
cp README-GITHUB.md README.md

# Değişiklikleri commit et
git add README.md
git commit -m "📝 GitHub README güncellendi"
git push
```

## 4. Repository Ayarları

### About Bölümü
- **Description**: `🤖 Scikit-learn tabanlı AI ile hava kalitesi analizi`
- **Website**: Projenizin demo linkini ekleyin
- **Topics**: `artificial-intelligence`, `scikit-learn`, `flask`, `air-quality`, `python`, `machine-learning`

### Branches
- **Default branch**: `main`
- **Branch protection**: İsteğe bağlı

## 5. Ekstra Özellikler

### Issues Templates
```bash
mkdir .github
mkdir .github/ISSUE_TEMPLATE
```

### GitHub Actions (CI/CD)
```bash
mkdir .github/workflows
```

### Wiki
- Repository Settings > Features > Wiki'yi aktif edin
- Detaylı dokümantasyon için kullanın

## 6. Repository Linki

Kurulum tamamlandıktan sonra repository linkiniz:
```
https://github.com/YOUR_USERNAME/ai-hava-kalitesi-analizoru
```

## 7. Clone Testi

Başkalarının projenizi klonlayabildiğini test edin:

```bash
# Test klasörü
cd /tmp
git clone https://github.com/YOUR_USERNAME/ai-hava-kalitesi-analizoru.git
cd ai-hava-kalitesi-analizoru
pip install -r requirements.txt
python app.py
```

## 8. README Badge'leri

Repository'nizde şu badge'leri kullanabilirsiniz:

```markdown
![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-v2.3+-green.svg)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-v1.7+-orange.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Stars](https://img.shields.io/github/stars/YOUR_USERNAME/ai-hava-kalitesi-analizoru)
![Forks](https://img.shields.io/github/forks/YOUR_USERNAME/ai-hava-kalitesi-analizoru)
```

## ✅ Kontrol Listesi

- [ ] GitHub repository oluşturuldu
- [ ] Yerel git kurulumu yapıldı
- [ ] İlk commit atıldı
- [ ] README güncellendi
- [ ] Repository ayarları yapıldı
- [ ] Clone testi başarılı
- [ ] Badge'ler eklendi

**Tebrikler! 🎉 Projeniz artık GitHub'da yayında!**

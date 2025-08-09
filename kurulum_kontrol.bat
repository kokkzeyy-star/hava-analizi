@echo off
echo ========================================
echo AI Destekli Havalandirma Hesaplayici
echo Kurulum Kontrol Scripti
echo ========================================
echo.

echo Python versiyonu kontrol ediliyor...
python --version
if %errorlevel% neq 0 (
    echo HATA: Python bulunamadi!
    echo Python 3.8+ kurulumu gerekli.
    pause
    exit /b 1
)

echo.
echo Gerekli kutuphaneler kuruluyor...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo HATA: Kutuphane kurulumu basarisiz!
    pause
    exit /b 1
)

echo.
echo Kurulum tamamlandi!
echo.
echo Simdi uygulamayi baslatmak icin:
echo 1. baslat.bat dosyasini calistirin
echo 2. Tarayicida http://127.0.0.1:8080 adresini acin
echo.
echo AI modelini egitmek icin:
echo 1. Uygulamayi baslatin
echo 2. Birkaç hava kalitesi olcumu yapin
echo 3. "AI Modelini Egit" butonuna tiklayin
echo.
pause 
@echo off
echo SmartAirScore - AI Tabanli Hava Kalitesi Skorlama Sistemi
echo ======================================================

REM Python'un yüklü olup olmadığını kontrol et
py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python bulunamadi!
    echo Lutfen Python'u https://www.python.org/downloads/ adresinden indirin ve yukleyin.
    echo Yukleme sirasinda "Add Python to PATH" secenegini isaretlemeyi unutmayin.
    pause
    exit /b 1
)

echo Python bulundu: 
py --version

REM Gerekli kütüphaneleri yükle
echo.
echo Gerekli kutuphaneler yukleniyor...
py -m pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo Kutuphane yukleme hatasi!
    echo Lutfen internet baglantinizi kontrol edin.
    pause
    exit /b 1
)

echo.
echo Uygulama baslatiliyor...
echo Tarayicinizda http://localhost:5000 adresini acin
echo.
py app.py

pause

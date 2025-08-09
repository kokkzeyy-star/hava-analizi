@echo off
echo Havalandirma & Hava Kalitesi Hesaplayicisi Baslatiliyor...
echo.

echo Gerekli kutuphaneler yukleniyor...
py -m pip install -r requirements.txt

echo.
echo Uygulama baslatiliyor...
echo Tarayicida http://127.0.0.1:8080 adresini acin
echo.

py app.py

pause 

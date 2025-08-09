#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Havalandırma Sistemi Hesaplayıcısı - Test Dosyası
"""

def test_hesaplayici():
    """Hesaplayıcı sınıfını test eder"""
    try:
        from hesaplamalar import HavalandirmaHesaplayici
        
        # Hesaplayıcı nesnesi oluştur
        hesaplayici = HavalandirmaHesaplayici()
        
        # Test 1: Hava akış hızı
        print("=== TEST 1: Hava Akış Hızı ===")
        hacim_akisi = 0.5  # m³/s
        cap = 0.3  # m
        kesit_alani = hesaplayici.duct_kesit_alani(cap)
        hiz = hesaplayici.hava_akis_hizi(hacim_akisi, kesit_alani)
        print(f"Hacimsel akış: {hacim_akisi} m³/s")
        print(f"Duct çapı: {cap} m")
        print(f"Kesit alanı: {kesit_alani:.6f} m²")
        print(f"Hava hızı: {hiz:.2f} m/s")
        
        # Test 2: Basınç kaybı
        print("\n=== TEST 2: Basınç Kaybı ===")
        uzunluk = 10  # m
        basinc_kaybi = hesaplayici.basinc_kaybi(hiz, uzunluk, cap)
        print(f"Duct uzunluğu: {uzunluk} m")
        print(f"Basınç kaybı: {basinc_kaybi:.2f} Pa")
        print(f"Basınç kaybı: {basinc_kaybi/1000:.3f} kPa")
        
        # Test 3: Fan gücü
        print("\n=== TEST 3: Fan Gücü ===")
        toplam_basinc = 500  # Pa
        fan_gucu = hesaplayici.fan_gucu(hacim_akisi, toplam_basinc)
        print(f"Toplam basınç artışı: {toplam_basinc} Pa")
        print(f"Fan gücü: {fan_gucu:.3f} kW")
        print(f"Fan gücü: {fan_gucu*1000:.1f} W")
        
        print("\n✅ Tüm testler başarılı!")
        return True
        
    except ImportError as e:
        print(f"❌ Import hatası: {e}")
        print("Lütfen gerekli kütüphanelerin yüklü olduğundan emin olun.")
        return False
    except Exception as e:
        print(f"❌ Test hatası: {e}")
        return False

if __name__ == "__main__":
    print("Havalandırma Sistemi Hesaplayıcısı - Test")
    print("=" * 50)
    test_hesaplayici() 
import numpy as np
import math

class HavalandirmaHesaplayici:
    def __init__(self):
        """Havalandırma sistemi hesaplayıcısı sınıfı"""
        self.g = 9.81  # Yerçekimi ivmesi (m/s²)
        self.rho = 1.225  # Hava yoğunluğu (kg/m³) - standart koşullar
    
    def hava_akis_hizi(self, hacim_akisi, duct_kesit_alani):
        """
        Hava akış hızını hesaplar
        
        Args:
            hacim_akisi (float): Hacimsel akış hızı (m³/s)
            duct_kesit_alani (float): Duct kesit alanı (m²)
        
        Returns:
            float: Hava akış hızı (m/s)
        """
        if duct_kesit_alani <= 0:
            raise ValueError("Duct kesit alanı sıfırdan büyük olmalıdır")
        
        hiz = hacim_akisi / duct_kesit_alani
        return hiz
    
    def basinc_kaybi(self, hiz, uzunluk, cap, puzluluk=0.00015, kinematik_viskozite=1.5e-5):
        """
        Duct içindeki basınç kaybını hesaplar (Darcy-Weisbach denklemi)
        
        Args:
            hiz (float): Hava hızı (m/s)
            uzunluk (float): Duct uzunluğu (m)
            cap (float): Duct çapı (m)
            puzluluk (float): Duct pürüzlülüğü (m) - varsayılan: galvanizli çelik
            kinematik_viskozite (float): Kinematik viskozite (m²/s)
        
        Returns:
            float: Basınç kaybı (Pa)
        """
        if cap <= 0 or uzunluk <= 0:
            raise ValueError("Çap ve uzunluk sıfırdan büyük olmalıdır")
        
        # Reynolds sayısı
        reynolds = (hiz * cap) / kinematik_viskozite
        
        # Pürüzlülük oranı
        puzluluk_orani = puzluluk / cap
        
        # Darcy sürtünme faktörü (Colebrook-White denklemi için yaklaşım)
        if reynolds < 2300:
            # Laminer akış
            f = 64 / reynolds
        else:
            # Türbülanslı akış - Swamee-Jain yaklaşımı
            f = 0.25 / (math.log10(puzluluk_orani/3.7 + 5.74/reynolds**0.9))**2
        
        # Basınç kaybı (Darcy-Weisbach)
        basinc_kaybi = f * (uzunluk / cap) * (self.rho * hiz**2) / 2
        
        return basinc_kaybi
    
    def fan_gucu(self, hacim_akisi, toplam_basinc_artisi, fan_verimi=0.7):
        """
        Fan gücünü hesaplar
        
        Args:
            hacim_akisi (float): Hacimsel akış hızı (m³/s)
            toplam_basinc_artisi (float): Toplam basınç artışı (Pa)
            fan_verimi (float): Fan verimi (0-1 arası)
        
        Returns:
            float: Fan gücü (kW)
        """
        if hacim_akisi <= 0 or toplam_basinc_artisi <= 0:
            raise ValueError("Hacim akışı ve basınç artışı sıfırdan büyük olmalıdır")
        
        if fan_verimi <= 0 or fan_verimi > 1:
            raise ValueError("Fan verimi 0-1 arasında olmalıdır")
        
        # Fan gücü (W)
        guc_w = (hacim_akisi * toplam_basinc_artisi) / fan_verimi
        
        # kW'ya çevir
        guc_kw = guc_w / 1000
        
        return guc_kw
    
    def duct_kesit_alani(self, cap):
        """
        Dairesel duct kesit alanını hesaplar
        
        Args:
            cap (float): Duct çapı (m)
        
        Returns:
            float: Kesit alanı (m²)
        """
        if cap <= 0:
            raise ValueError("Çap sıfırdan büyük olmalıdır")
        
        alan = math.pi * (cap / 2)**2
        return alan
    
    def duct_cap_hesapla(self, hacim_akisi, hiz):
        """
        Belirli bir hız için gerekli duct çapını hesaplar
        
        Args:
            hacim_akisi (float): Hacimsel akış hızı (m³/s)
            hiz (float): İstenen hava hızı (m/s)
        
        Returns:
            float: Gerekli duct çapı (m)
        """
        if hacim_akisi <= 0 or hiz <= 0:
            raise ValueError("Hacim akışı ve hız sıfırdan büyük olmalıdır")
        
        kesit_alani = hacim_akisi / hiz
        cap = math.sqrt((4 * kesit_alani) / math.pi)
        
        return cap
    
    def toplam_basinc_artisi(self, statik_basinc, dinamik_basinc, basinc_kaybi):
        """
        Toplam basınç artışını hesaplar
        
        Args:
            statik_basinc (float): Statik basınç (Pa)
            dinamik_basinc (float): Dinamik basınç (Pa)
            basinc_kaybi (float): Basınç kaybı (Pa)
        
        Returns:
            float: Toplam basınç artışı (Pa)
        """
        toplam = statik_basinc + dinamik_basinc + basinc_kaybi
        return toplam
    
    def dinamik_basinc(self, hiz):
        """
        Dinamik basıncı hesaplar
        
        Args:
            hiz (float): Hava hızı (m/s)
        
        Returns:
            float: Dinamik basınç (Pa)
        """
        dinamik_basinc = 0.5 * self.rho * hiz**2
        return dinamik_basinc 
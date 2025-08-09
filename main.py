import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from hesaplamalar import HavalandirmaHesaplayici

class HavalandirmaUygulamasi:
    def __init__(self, root):
        self.root = root
        self.root.title("Havalandırma Sistemi Hesaplayıcısı")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Hesaplayıcı nesnesi
        self.hesaplayici = HavalandirmaHesaplayici()
        
        # Ana frame
        self.ana_frame = ttk.Frame(root, padding="10")
        self.ana_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Başlık
        baslik = ttk.Label(self.ana_frame, text="HAVALANDIRMA SİSTEMİ HESAPLAYICISI", 
                          font=('Arial', 16, 'bold'))
        baslik.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Notebook (sekmeli arayüz)
        self.notebook = ttk.Notebook(self.ana_frame)
        self.notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Sekmeleri oluştur
        self.hava_akis_hizi_sekmesi()
        self.basinc_kaybi_sekmesi()
        self.fan_gucu_sekmesi()
        self.sonuclar_sekmesi()
        
        # Grid ağırlıkları
        self.ana_frame.columnconfigure(0, weight=1)
        self.ana_frame.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def hava_akis_hizi_sekmesi(self):
        """Hava akış hızı hesaplama sekmesi"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Hava Akış Hızı")
        
        # Başlık
        ttk.Label(frame, text="Hava Akış Hızı Hesaplama", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Giriş alanları
        ttk.Label(frame, text="Hacimsel Akış Hızı (m³/s):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.hacim_akisi_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.hacim_akisi_var, width=20).grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Duct Çapı (m):").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.duct_cap_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.duct_cap_var, width=20).grid(row=2, column=1, padx=5, pady=5)
        
        # Hesapla butonu
        ttk.Button(frame, text="Hesapla", command=self.hava_akis_hizi_hesapla).grid(row=3, column=0, columnspan=2, pady=20)
        
        # Sonuç alanı
        self.hava_akis_sonuc = scrolledtext.ScrolledText(frame, height=8, width=50)
        self.hava_akis_sonuc.grid(row=4, column=0, columnspan=2, padx=5, pady=5)
    
    def basinc_kaybi_sekmesi(self):
        """Basınç kaybı hesaplama sekmesi"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Basınç Kaybı")
        
        # Başlık
        ttk.Label(frame, text="Basınç Kaybı Hesaplama", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Giriş alanları
        ttk.Label(frame, text="Hava Hızı (m/s):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.hiz_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.hiz_var, width=20).grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Duct Uzunluğu (m):").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.uzunluk_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.uzunluk_var, width=20).grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Duct Çapı (m):").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.basinc_cap_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.basinc_cap_var, width=20).grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Pürüzlülük (m):").grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        self.puzluluk_var = tk.StringVar(value="0.00015")
        ttk.Entry(frame, textvariable=self.puzluluk_var, width=20).grid(row=4, column=1, padx=5, pady=5)
        
        # Hesapla butonu
        ttk.Button(frame, text="Hesapla", command=self.basinc_kaybi_hesapla).grid(row=5, column=0, columnspan=2, pady=20)
        
        # Sonuç alanı
        self.basinc_sonuc = scrolledtext.ScrolledText(frame, height=8, width=50)
        self.basinc_sonuc.grid(row=6, column=0, columnspan=2, padx=5, pady=5)
    
    def fan_gucu_sekmesi(self):
        """Fan gücü hesaplama sekmesi"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Fan Gücü")
        
        # Başlık
        ttk.Label(frame, text="Fan Gücü Hesaplama", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Giriş alanları
        ttk.Label(frame, text="Hacimsel Akış Hızı (m³/s):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.fan_hacim_akisi_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.fan_hacim_akisi_var, width=20).grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Toplam Basınç Artışı (Pa):").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.toplam_basinc_var = tk.StringVar()
        ttk.Entry(frame, textvariable=self.toplam_basinc_var, width=20).grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Fan Verimi (0-1):").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.fan_verimi_var = tk.StringVar(value="0.7")
        ttk.Entry(frame, textvariable=self.fan_verimi_var, width=20).grid(row=3, column=1, padx=5, pady=5)
        
        # Hesapla butonu
        ttk.Button(frame, text="Hesapla", command=self.fan_gucu_hesapla).grid(row=4, column=0, columnspan=2, pady=20)
        
        # Sonuç alanı
        self.fan_sonuc = scrolledtext.ScrolledText(frame, height=8, width=50)
        self.fan_sonuc.grid(row=5, column=0, columnspan=2, padx=5, pady=5)
    
    def sonuclar_sekmesi(self):
        """Sonuçları görüntüleme sekmesi"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Sonuçlar")
        
        # Başlık
        ttk.Label(frame, text="Hesaplama Sonuçları", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Sonuçlar listesi
        self.sonuclar_listesi = scrolledtext.ScrolledText(frame, height=20, width=80)
        self.sonuclar_listesi.grid(row=1, column=0, columnspan=2, padx=5, pady=5)
        
        # Temizle butonu
        ttk.Button(frame, text="Sonuçları Temizle", command=self.sonuclari_temizle).grid(row=2, column=0, columnspan=2, pady=10)
    
    def hava_akis_hizi_hesapla(self):
        """Hava akış hızını hesaplar"""
        try:
            hacim_akisi = float(self.hacim_akisi_var.get())
            cap = float(self.duct_cap_var.get())
            
            # Kesit alanını hesapla
            kesit_alani = self.hesaplayici.duct_kesit_alani(cap)
            
            # Hava akış hızını hesapla
            hiz = self.hesaplayici.hava_akis_hizi(hacim_akisi, kesit_alani)
            
            # Dinamik basıncı hesapla
            dinamik_basinc = self.hesaplayici.dinamik_basinc(hiz)
            
            # Sonuçları göster
            sonuc_text = f"""HAVA AKIŞ HIZI HESAPLAMA SONUÇLARI
{'='*50}
Giriş Değerleri:
- Hacimsel Akış Hızı: {hacim_akisi:.3f} m³/s
- Duct Çapı: {cap:.3f} m

Hesaplama Sonuçları:
- Duct Kesit Alanı: {kesit_alani:.6f} m²
- Hava Akış Hızı: {hiz:.2f} m/s
- Dinamik Basınç: {dinamik_basinc:.2f} Pa

Not: Hava hızı genellikle 2-8 m/s arasında olmalıdır.
"""
            
            self.hava_akis_sonuc.delete(1.0, tk.END)
            self.hava_akis_sonuc.insert(1.0, sonuc_text)
            
            # Sonuçları ana listeye ekle
            self.sonuclara_ekle("Hava Akış Hızı", sonuc_text)
            
        except ValueError as e:
            messagebox.showerror("Hata", f"Lütfen geçerli sayısal değerler girin: {str(e)}")
        except Exception as e:
            messagebox.showerror("Hata", f"Hesaplama hatası: {str(e)}")
    
    def basinc_kaybi_hesapla(self):
        """Basınç kaybını hesaplar"""
        try:
            hiz = float(self.hiz_var.get())
            uzunluk = float(self.uzunluk_var.get())
            cap = float(self.basinc_cap_var.get())
            puzluluk = float(self.puzluluk_var.get())
            
            # Basınç kaybını hesapla
            basinc_kaybi = self.hesaplayici.basinc_kaybi(hiz, uzunluk, cap, puzluluk)
            
            # Reynolds sayısını hesapla
            reynolds = (hiz * cap) / 1.5e-5
            
            # Sonuçları göster
            sonuc_text = f"""BASINÇ KAYBI HESAPLAMA SONUÇLARI
{'='*50}
Giriş Değerleri:
- Hava Hızı: {hiz:.2f} m/s
- Duct Uzunluğu: {uzunluk:.2f} m
- Duct Çapı: {cap:.3f} m
- Pürüzlülük: {puzluluk:.6f} m

Hesaplama Sonuçları:
- Reynolds Sayısı: {reynolds:.0f}
- Basınç Kaybı: {basinc_kaybi:.2f} Pa
- Basınç Kaybı: {basinc_kaybi/1000:.3f} kPa

Not: Basınç kaybı genellikle 50-500 Pa arasında olmalıdır.
"""
            
            self.basinc_sonuc.delete(1.0, tk.END)
            self.basinc_sonuc.insert(1.0, sonuc_text)
            
            # Sonuçları ana listeye ekle
            self.sonuclara_ekle("Basınç Kaybı", sonuc_text)
            
        except ValueError as e:
            messagebox.showerror("Hata", f"Lütfen geçerli sayısal değerler girin: {str(e)}")
        except Exception as e:
            messagebox.showerror("Hata", f"Hesaplama hatası: {str(e)}")
    
    def fan_gucu_hesapla(self):
        """Fan gücünü hesaplar"""
        try:
            hacim_akisi = float(self.fan_hacim_akisi_var.get())
            toplam_basinc = float(self.toplam_basinc_var.get())
            fan_verimi = float(self.fan_verimi_var.get())
            
            # Fan gücünü hesapla
            fan_gucu = self.hesaplayici.fan_gucu(hacim_akisi, toplam_basinc, fan_verimi)
            
            # Sonuçları göster
            sonuc_text = f"""FAN GÜCÜ HESAPLAMA SONUÇLARI
{'='*50}
Giriş Değerleri:
- Hacimsel Akış Hızı: {hacim_akisi:.3f} m³/s
- Toplam Basınç Artışı: {toplam_basinc:.2f} Pa
- Fan Verimi: {fan_verimi:.2f}

Hesaplama Sonuçları:
- Fan Gücü: {fan_gucu:.3f} kW
- Fan Gücü: {fan_gucu*1000:.1f} W

Not: Fan gücü seçiminde %20-30 güvenlik payı eklenmelidir.
"""
            
            self.fan_sonuc.delete(1.0, tk.END)
            self.fan_sonuc.insert(1.0, sonuc_text)
            
            # Sonuçları ana listeye ekle
            self.sonuclara_ekle("Fan Gücü", sonuc_text)
            
        except ValueError as e:
            messagebox.showerror("Hata", f"Lütfen geçerli sayısal değerler girin: {str(e)}")
        except Exception as e:
            messagebox.showerror("Hata", f"Hesaplama hatası: {str(e)}")
    
    def sonuclara_ekle(self, baslik, sonuc):
        """Sonuçları ana listeye ekler"""
        self.sonuclar_listesi.insert(tk.END, f"\n{baslik.upper()}\n")
        self.sonuclar_listesi.insert(tk.END, f"{'='*50}\n")
        self.sonuclar_listesi.insert(tk.END, sonuc)
        self.sonuclar_listesi.insert(tk.END, "\n" + "="*80 + "\n")
        self.sonuclar_listesi.see(tk.END)
    
    def sonuclari_temizle(self):
        """Sonuçları temizler"""
        self.sonuclar_listesi.delete(1.0, tk.END)

def main():
    root = tk.Tk()
    app = HavalandirmaUygulamasi(root)
    root.mainloop()

if __name__ == "__main__":
    main() 
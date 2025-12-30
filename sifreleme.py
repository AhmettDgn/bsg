def yeni_sifreleme_algoritmasi():
    print("--- Gelişmiş Okul Projesi Şifreleme (V2) ---")
    password = input("Lütfen şifrenizi girin: ")
    
    if not password:
        print("Hata: Şifre boş olamaz!")
        return

    toplam_deger = 0
    uzunluk = len(password)
    
    # Oluşan sayıları tutacağımız liste
    sifre_parcalari = []
    
    print("\n--- Adım 1: Karakterleri Değere Çevirme ---")
    
    for karakter in password:
        deger = 0
        
        if karakter.isalpha():
            # a=1, b=2 ... z=26 mantığı
            harf_sirasi = ord(karakter.lower()) - 96
            if 1 <= harf_sirasi <= 26:
                deger = harf_sirasi
                print(f"'{karakter}' -> {deger} (Harf Sırası)")
            else:
                print(f"'{karakter}' -> 0 (Standart dışı harf)")
                
        elif karakter.isdigit():
            deger = int(karakter)
            print(f"'{karakter}' -> {deger} (Sayı Değeri)")
            
        else:
            print(f"'{karakter}' -> 0 (Sembol)")
            
        # Değeri toplam değişkene ekle
        toplam_deger += deger
        # Değeri şifre parçaları listesine ekle (string olarak)
        sifre_parcalari.append(str(deger))

    print("\n--- Adım 2: Mod Hesabı ---")
    mod_sonuc = toplam_deger % uzunluk
    
    print(f"Toplam Değer: {toplam_deger}")
    print(f"Karakter Sayısı: {uzunluk}")
    print(f"İşlem: {toplam_deger} MOD {uzunluk} = {mod_sonuc}")
    
    print("\n--- Adım 3: Birleştirme ---")
    # Mevcut sayı dizisine mod sonucunu ekliyoruz
    ham_sifre = "".join(sifre_parcalari)
    final_sifre = ham_sifre + str(mod_sonuc)
    
    print(f"Harf/Sayı Dizisi: {ham_sifre}")
    print(f"Sona Eklenen Mod: {mod_sonuc}")
    print("-" * 30)
    print(f"SONUÇ ŞİFRE: {final_sifre}")
    print("-" * 30)

# Kodu çalıştır
if __name__ == "__main__":
    yeni_sifreleme_algoritmasi()
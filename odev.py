# --- BÖLÜM 1: print() ve Yorum Satırları ---
print("Merhaba, Python Dünyası!")

# sep parametresi ile kelimeleri ayırma
print("Python", "öğrenmek", "çok", "eğlenceli", sep="-")

# end parametresi ile yan yana yazdırma
print("Adım:", end=" ")
print("Eyüp Arda") 

# Kaçış karakterleri kullanımı
print("\nPython Dersleri:\n\t- Konu 1\n\t- Konu 2")

# Değişken tanımlama ve yorumlar
isim = "Ahmet" # İsim bilgisini tutar
yas = 25       # Yaş bilgisini tutar

"""
Bu kod bloğu, değişkenlerin değerlerini
ekrana yazdırmak için kullanılır.
"""
print(isim)
print(yas)


# --- BÖLÜM 2: Değişkenler ve Veri Tipleri ---
ad = "Eyüp Arda"      # string
dogum_yili = 2006     # integer
boy = 1.80            # float
ogrenci_mi = True     # boolean

# f-string ile cümle yazdırma
print(f"Benim adım {ad}, {dogum_yili} yılında doğdum. Boyum {boy} metre ve öğrencilik durumum: {ogrenci_mi}.")

# Koleksiyon veri tipleri
favori_meyveler = ["Elma", "Muz", "Çilek"]
araba_bilgileri = ("Volvo", "XC90", 2020)
ogrenci_notlari = {85, 90, 78}
kisi_bilgileri = {"ad": "Eyüp Arda", "soyad": "Babur", "sehir": "İstanbul"}


# --- BÖLÜM 3: Tip Dönüşümleri ---
# String -> Int dönüşümü
veri = "1923"
sayi_veri = int(veri)
print("Dönüşüm Sonucu:", sayi_veri + 100)

# Kullanıcıdan yaş alma (Input)

yas_input = input("Lütfen yaşınızı girin: ")
yas_int = int(yas_input)
print(f"10 yıl sonra {yas_int + 10} yaşında olacaksınız.")


# --- BÖLÜM 4: Operatörler ---
sayi1 = 50
sayi2 = 15

# Matematiksel işlemler
print(f"Toplam: {sayi1 + sayi2}")
print(f"Fark: {sayi1 - sayi2}")
print(f"Çarpım: {sayi1 * sayi2}")
print(f"Bölüm: {sayi1 / sayi2}")

# Karşılaştırma operatörleri
girilen_sayi = int(input("Karşılaştırma için bir sayı girin: "))
print(f"100'den büyük mü? {girilen_sayi > 100}")
print(f"100'e eşit mi? {girilen_sayi == 100}")
print(f"100'den küçük mü? {girilen_sayi < 100}")

# Mantıksal operatörler

kullanici_girisi = input("Kullanıcı adı: ")
sifre_girisi = input("Şifre: ")
giris_basarili_mi = (kullanici_girisi == "admin") and (sifre_girisi == "12345")
print(f"Giriş Başarılı mı? {giris_basarili_mi}")


# --- BÖLÜM 5: Math Modülü ---
import math

r = 7
alan = math.pi * math.pow(r, 2)
cevre = 2 * math.pi * r
print(f"Daire Alanı: {alan:.2f}") # .2f virgülden sonra 2 basamak gösterir
print(f"Daire Çevresi: {cevre:.2f}")

# Liste fonksiyonları
sayilar = [15, 4, 27, 13, 32, 8]
print(f"En büyük: {max(sayilar)}")
print(f"En küçük: {min(sayilar)}")
print(f"Toplam: {sum(sayilar)}")
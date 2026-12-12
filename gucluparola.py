import random

kucuk_harf = "abcdefghijklmnopqrstuvwxyzçğıöşü"
buyuk_harf = "ABCDEFGHIJKLMNOPQRSTUVWXYZÇĞIİÖŞÜ"
rakam = "0123456789"
ozel_karakter = "!@#$%^&*()-_=+?.:,;/><€~"


print("   Güçlü Parola Oluşturma ve Güvenlik Analizi ")


secim = input("   Parolanızı analiz etmek için (A), otomatik güçlü parola üretmek için (O) yazınız: ")

if secim == "A" or secim == "a":
  guclu_parola = False # henüz parola girilmediği için başlangıçta parolayı güçlü algılamaması içinn yazıyoruz

  while  guclu_parola == False: 
    parola = input("   Analiz edilecek parolayı giriniz: ")  # kullanıcıdan parola girmesi beklenir

    kucuk_var = False
    buyuk_var = False # ilk başta false olur eğer true olsaydı otomatik karakter parolada var sayılırdı ve analiz etmezdi
    rakam_var = False
    ozel_var = False
    uzunluk = 0

    for karakter in parola: 
      uzunluk = uzunluk + 1 # parolada her karakterde 1 artırıyor parolanının uzunluğu bu şekilde buluyor
      if karakter in kucuk_harf:
        kucuk_var = True     
      if karakter in buyuk_harf:
        buyuk_var = True  # eğer bu gruptan karakter görürse true yazar
      if karakter in rakam: 
        rakam_var = True
      if karakter in ozel_karakter:
        ozel_var = True

    olmasıgerekenler = []  # parolada olması gerekenler burada listelenir 

    if kucuk_var == False:
      olmasıgerekenler = olmasıgerekenler + ["- Küçük harf (a-z) ekle"]  # eğer kucuk harf görmezse bu mesajı olmasıgerekenler listesinde gösterir

    if buyuk_var == False:
      olmasıgerekenler = olmasıgerekenler + ["- Büyük harf (A-Z) ekle"]

    if rakam_var == False:
      olmasıgerekenler = olmasıgerekenler + [" Rakam (0-9) ekle."]

    if ozel_var == False:
      olmasıgerekenler = olmasıgerekenler + ["- Özel karakter (!, @, #, ? vb.) ekle"]

    if uzunluk < 8:
      olmasıgerekenler =  + ["- Parola en az 8 karakter uzunluğunda olmalıdır."] # girilen parola 8 karakterden az ise uyarı mesajı verir

    print("Parola Uzunluğu :", uzunluk, "karakter") #karakter sayısını ekrana yazdırır


    if olmasıgerekenler == []:
      print("Durum : PAROLA GÜÇLÜ")  
      guclu_parola = True    # while döngüsünden çıkıp false şartını bozar  kullanıcıyı programı sonlandırmaya yönlendirir
    else: 
      print("Durum : PAROLA ZAYIF") 
      print("Eksik Kriterler :")    # eğer parola zayıfsa direkt eksik kriterler yazdırır
      for mesaj in olmasıgerekenler: 
        print(mesaj) # parolanın her elemanını olmasıgerekenlerde tek tek kontrol eder ve mesajı yazdırır
      print(" Eksikleri tamamla ve tekrar dene.") 

else:
  tekrar = "E" #başlangıçta e verilir çünkü tekrar değerinin tanımlamazsak boş algılayıp çalışmaz
  tum_karakterler = kucuk_harf  + buyuk_harf + rakam + ozel_karakter # tüm karakterler bir kümede toplanır

  while tekrar == "E" or tekrar == "e":
    rastgele = [] #her yeni parola üretiminde yan yana olmaması için listeyi sıfırlar

    rastgele = rastgele + [random.choice(kucuk_harf)]
    rastgele = rastgele + [random.choice(buyuk_harf)]
    rastgele = rastgele + [random.choice(rakam)] # yaptığım rastgele listesinin içine rastgele seçilen bir karakter ekleniyor
    rastgele = rastgele + [random.choice(ozel_karakter)]

    for i in range(12): # yukarıda zaten 4 karakter cepte olduğundan parolayı 16 karaktere tamamlamamak için 12 kez döndürüp parolayı tamamlıyor
      rastgele = rastgele + [random.choice(tum_karakterler)]  #yukarıda yaptığımız tum karakterler listesinden rastgele seçer

    random.shuffle(rastgele)#karakterlerin yerini değiştirir sabit sırayla oluşmmaması için

    yeni_parola = ""  #16 karakteri yan yana yazar
    yeni_uzunluk = 0       
    for karakter in rastgele:
      yeni_parola = yeni_parola + karakter
      yeni_uzunluk = yeni_uzunluk + 1 #ilk başta 0 ile başlatılır eklenen her karaktede sayaç 1 artar döngü bitince 16 karaktere tamamlar


    print("Otomatik Parola :", yeni_parola) 
    print("Parola Uzunluğu :", yeni_uzunluk, "karakter") #parolayı yazdırır ve parola uzunluğunu gösterir
  

    tekrar = input(" Başka bir parola daha üretilsin mi? (E/H): ") #kullanıcıdan klavye girişi beklenir

input("Pencereyi kapatmak için Enter tuşuna bas")  #eğer kullanıcı H tuşuna basarsa buraya yönlendirilir ve entere basınca uyg kapanır 

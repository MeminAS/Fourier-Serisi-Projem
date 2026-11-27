// Dosya adı sınıf adıyla aynı olmalı: veri_yapilari_0.java
public class veri_yapilari_0 {

    // ---- ALANLAR (sınıfın değişkenleri) ----
    int boyut;            // dizinin toplam kapasitesi (kaç eleman sığar)
    String[] elemanlar;   // kelimeleri tuttuğumuz asıl dizi
    int indis;            // şu an kaç eleman dolu; aynı zamanda bir sonraki boş yerin indeksi

    // ---- DİZİYİ OLUŞTURMA ----
    public void dizi(int boyut) {
        this.boyut = boyut;                    // gelen boyutu alana kaydet
        this.elemanlar = new String[boyut];    // o boyutta boş (null) bir String dizisi oluştur
        this.indis = 0;                        // başta hiç eleman yok
    }

    // ---- EKLEME ----
    public void ekle(String kelime) {
        if (this.indis < this.boyut) {                 // hâlâ yer var mı?
            this.elemanlar[this.indis] = kelime;       // kelimeyi sıradaki boş yere yaz
            this.indis++;                              // bir sonraki boş yere geç
        } else {
            System.out.println("DİZİ DOLU");           // yer yoksa uyar
        }
    }

    // ---- ARAMA ----
    // Kelimeyi bulursa indeksini, bulamazsa -1 döndürür
    public int arama(String kelime) {
        for (int i = 0; i < this.indis; i++) {         // sadece dolu kısımda (0 ... indis-1) ara
            if (this.elemanlar[i].equals(kelime)) {    // String karşılaştırması equals ile yapılır
                return i;                              // bulundu: indeksi döndür
            }
        }
        return -1;                                     // döngü bitti, bulunamadı
    }

    // ---- SİLME ----
    public void sil(String kelime) {
        int i = arama(kelime);                         // silinecek kelimenin indeksini bul
        if (i != -1) {                                 // bulunduysa
            while (i < this.indis - 1) {               // son elemana kadar
                this.elemanlar[i] = this.elemanlar[i + 1];  // sağdaki elemanı bir sola kaydır
                i++;
            }
            this.indis--;                              // eleman sayısını azalt (son kopya artık sayılmaz)
        } else {
            System.out.println("SİLİNECEK BULUNAMADI");
        }
    }

    // ---- GÜNCELLEME ----
    public void guncelle(String silinecek, String kelime) {
        int i = arama(silinecek);                      // eski kelimenin indeksini bul
        if (i != -1) {
            this.elemanlar[i] = kelime;                // o yerin üzerine yeni kelimeyi yaz
        } else {
            System.out.println("GÜNCELLENECEK KELİME BULUNAMADI");
        }
    }

    // ---- YAZDIRMA ----
    public void yazdir() {
        for (int i = 0; i < this.indis; i++) {         // sadece dolu kısmı yazdır
            System.out.println(this.elemanlar[i]);
        }
    }

    // ---- PROGRAMIN BAŞLANGIÇ NOKTASI ----
    public static void main(String[] args) {
        veri_yapilari_0 v = new veri_yapilari_0();     // nesne oluştur
        v.dizi(5);                                     // 5 kapasiteli dizi hazırla

        // EKLE
        v.ekle("Ali");
        v.ekle("Veli");
        v.ekle("Ahmet");
        v.ekle("Mehmet");
        System.out.println("İLK HALİ:");
        v.yazdir();                                    // Ali, Veli, Ahmet, Mehmet

        // GÜNCELLE
        v.guncelle("Veli", "Hasan");                   // Veli -> Hasan
        System.out.println("\nGÜNCELLENMİŞ HALİ:");
        v.yazdir();                                    // Ali, Hasan, Ahmet, Mehmet

        // SİL
        v.sil("Ahmet");                                // Ahmet silinir, Mehmet sola kayar
        System.out.println("\nSİLİNMİŞ HALİ:");
        v.yazdir();                                    // Ali, Hasan, Mehmet
    }
}

// a) Bağlı liste düğüm yapısı
class OgrenciDugum5 {
    int numara;
    String isim;
    double vize;
    double genel;
    OgrenciDugum5 sonraki;

    public OgrenciDugum5(int numara, String isim, double vize, double genel) {
        this.numara = numara;
        this.isim = isim;
        this.vize = vize;
        this.genel = genel;
        this.sonraki = null;
    }

    public double ortalamaHesapla() {
        return (vize * 0.4) + (genel * 0.6);
    }
}

class OgrenciBagliListe {
    OgrenciDugum5 head;
    OgrenciDugum5 tail;

    public void ekle(int numara, String isim, double vize, double genel) {
        OgrenciDugum5 yeni = new OgrenciDugum5(numara, isim, vize, genel);
        if (head == null) {
            head = yeni;
            tail = yeni;
        } else {
            tail.sonraki = yeni;
            tail = yeni;
        }
    }

    // b) Sınıftaki öğrencilerin ortalamasını bulan metot
    public double sinifOrtalamasiBul() {
        if (head == null) {
            return 0.0;
        }

        double toplam = 0.0;
        int ogrenciSayisi = 0;
        OgrenciDugum5 gecici = head;

        while (gecici != null) {
            toplam += gecici.ortalamaHesapla();
            ogrenciSayisi++;
            gecici = gecici.sonraki;
        }

        return toplam / ogrenciSayisi;
    }

    // c) Sınıf ortalamasından küçükleri ALT, büyükleri UST listesine aktaran metot
    public void altUstAyir(OgrenciBagliListe ALT, OgrenciBagliListe UST) {
        double sinifOrt = sinifOrtalamasiBul();
        OgrenciDugum5 gecici = head;

        while (gecici != null) {
            double ogrOrt = gecici.ortalamaHesapla();

            if (ogrOrt < sinifOrt) {
                ALT.ekle(gecici.numara, gecici.isim, gecici.vize, gecici.genel);
            } else if (ogrOrt > sinifOrt) {
                UST.ekle(gecici.numara, gecici.isim, gecici.vize, gecici.genel);
            }

            gecici = gecici.sonraki;
        }
    }

    public void yazdir(String baslik) {
        System.out.println("=== " + baslik + " ===");
        if (head == null) {
            System.out.println("Liste boş.\n");
            return;
        }

        OgrenciDugum5 gecici = head;
        while (gecici != null) {
            System.out.printf("No: %d | İsim: %-7s | Vize: %5.1f | Genel: %5.1f | Ort: %5.2f%n",
                    gecici.numara, gecici.isim, gecici.vize, gecici.genel, gecici.ortalamaHesapla());
            gecici = gecici.sonraki;
        }
        System.out.println();
    }
}

public class liste_kuruk {
    public static void main(String[] args) {
        OgrenciBagliListe sinifListesi = new OgrenciBagliListe();
        OgrenciBagliListe ALT = new OgrenciBagliListe();
        OgrenciBagliListe UST = new OgrenciBagliListe();

        sinifListesi.ekle(101, "Ahmet", 45, 50);
        sinifListesi.ekle(102, "Ayşe", 80, 90);
        sinifListesi.ekle(103, "Mehmet", 30, 40);
        sinifListesi.ekle(104, "Zeynep", 70, 85);
        sinifListesi.ekle(105, "Can", 60, 60);

        sinifListesi.yazdir("TÜM SINIF LİSTESİ");

        double sinifOrt = sinifListesi.sinifOrtalamasiBul();
        System.out.printf("Sınıf Ortalaması: %.2f%n%n", sinifOrt);

        sinifListesi.altUstAyir(ALT, UST);

        ALT.yazdir("ALT LİSTESİ (Ortalamadan Küçükler)");
        UST.yazdir("UST LİSTESİ (Ortalamadan Büyükler)");
    }
}
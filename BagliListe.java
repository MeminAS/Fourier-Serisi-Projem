public class BagliListe {

    // Listedeki tek bir elemanı temsil eder
    private static class Dugum {
        int veri;        // Düğümün tuttuğu değer
        Dugum sonraki;   // Bir sonraki düğümü işaret eder

        Dugum(int veri) {
            this.veri = veri;
            this.sonraki = null;
        }
    }

    private Dugum bas; // Listenin ilk düğümü (başlangıçta null)

    // Listenin başına ekler. Karmaşıklık: O(1)
    public void basaEkle(int veri) {
        Dugum yeni = new Dugum(veri);
        yeni.sonraki = bas;
        bas = yeni;
    }

    // Listenin sonuna ekler. Karmaşıklık: O(n)
    public void sonaEkle(int veri) {
        Dugum yeni = new Dugum(veri);
        if (bas == null) {
            bas = yeni;
            return;
        }
        Dugum gecici = bas;
        while (gecici.sonraki != null) {
            gecici = gecici.sonraki;
        }
        gecici.sonraki = yeni;
    }

    // İlk bulunan değeri listeden siler
    public void sil(int veri) {
        // Silinecek eleman ilk düğümse
        if (bas != null && bas.veri == veri) {
            bas = bas.sonraki;
            return;
        }

        // Silinecek elemanı ara (bir önceki düğümü takip et)
        Dugum onceki = null;
        Dugum gecici = bas;
        while (gecici != null && gecici.veri != veri) {
            onceki = gecici;
            gecici = gecici.sonraki;
        }

        if (gecici == null) {
            System.out.println(veri + " listede bulunamadı.");
            return;
        }

        onceki.sonraki = gecici.sonraki; // Düğümü aradan çıkar
    }

    // Değer listede var mı kontrol eder
    public boolean ara(int veri) {
        Dugum gecici = bas;
        while (gecici != null) {
            if (gecici.veri == veri) {
                return true;
            }
            gecici = gecici.sonraki;
        }
        return false;
    }

    // Listeyi ekrana yazdırır
    public void yazdir() {
        Dugum gecici = bas;
        StringBuilder sb = new StringBuilder();
        while (gecici != null) {
            sb.append(gecici.veri).append(" -> ");
            gecici = gecici.sonraki;
        }
        sb.append("null");
        System.out.println(sb);
    }

    // --- Kullanım ---
    public static void main(String[] args) {
        BagliListe liste = new BagliListe();
        liste.sonaEkle(10);
        liste.sonaEkle(20);
        liste.sonaEkle(30);
        liste.basaEkle(5);
        liste.yazdir();                     // 5 -> 10 -> 20 -> 30 -> null

        liste.sil(20);
        liste.yazdir();                     // 5 -> 10 -> 30 -> null

        System.out.println(liste.ara(10));  // true
        System.out.println(liste.ara(90));  // false
    }
}
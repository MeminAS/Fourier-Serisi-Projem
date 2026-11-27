public class veri_yapilari_1 {
    public static void enBuyukAltDizi(int[] dizi) {
        if (dizi == null || dizi.length == 0) {
            System.out.println("Dizi boş olamaz!");
            return;
        }
        int maxToplam = dizi[0];
        int guncelToplam = dizi[0];
        int baslangic = 0;
        int bitis = 0;
        int geciciBaslangic = 0;
        for (int i = 1; i < dizi.length; i++) {
            // Eğer önceki toplam negatif katkı yapıyorsa, yeni alt diziye buradan başla
            if (dizi[i] > guncelToplam + dizi[i]) {
                guncelToplam = dizi[i];
                geciciBaslangic = i;
            } else {
                guncelToplam += dizi[i];
            }
            // En büyük toplam güncellenirse indeksleri de güncelle
            if (guncelToplam > maxToplam) {
                maxToplam = guncelToplam;
                baslangic = geciciBaslangic;
                bitis = i;
            }
        }
        // Sonuçları ekrana yazdır
        System.out.println("En büyük toplam: " + maxToplam);
        System.out.print("En büyük toplama sahip alt dizi: [");
        for (int i = baslangic; i <= bitis; i++) {
            System.out.print(dizi[i] + (i < bitis ? ", " : ""));
        }
        System.out.println("]");
        System.out.println("Alt dizi aralığı (indeks): " + baslangic + " ile " + bitis + " arası\n");
    }
    public static void main(String[] args) {
        // Örnek 1: Karışık pozitif ve negatif sayılar
        int[] dizi1 = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
        System.out.println("--- Örnek 1 ---");
        enBuyukAltDizi(dizi1);
        // Örnek 2: Tümü negatif sayılardan oluşan dizi
        int[] dizi2 = {-8, -3, -6, -2, -5, -4};
        System.out.println("--- Örnek 2 (Tümü Negatif) ---");
        enBuyukAltDizi(dizi2);
        // Örnek 3: Pozitif ağırlıklı dizi
        int[] dizi3 = {2, 3, -1, 4, 5, -2};
        System.out.println("--- Örnek 3 ---");
        enBuyukAltDizi(dizi3);
    }
}


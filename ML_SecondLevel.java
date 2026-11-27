import java.util.Scanner;

public class ML_SecondLevel {

    public static void main(String[] args) {

        //VERİ KISMI: 8 öğrenci, her birinin 2 özelliği var

        String[] isimler       = {"Ali", "Ayşe", "Mehmet", "Zeynep", "Can", "Elif", "Burak", "Deniz"};
        double[] calismaSaati  = {1,     2,      2,        3,        5,     6,      7,       8};
        double[] uykuSaati     = {4,     5,      8,        4,        7,     6,      8,       5};
        int[]    gectiMi       = {0,     0,      1,        0,        1,     1,      1,       1};

        int k = 3;   // kaç komşuya bakacağız

        //YENİ ÖĞRENCİYİ KLAVYEDEN AL

        Scanner klavye = new Scanner(System.in);
        klavye.useLocale(java.util.Locale.US);   // ondalık sayıyı nokta ile yaz

        System.out.print("Yeni öğrencinin çalışma saati: ");
        double yeniCalisma = klavye.nextDouble();
        System.out.print("Yeni öğrencinin uyku saati: ");
        double yeniUyku = klavye.nextDouble();

        //1. ADIM: herkese olan uzaklığı hesapla

        double[] uzakliklar = new double[isimler.length];

        for (int i = 0; i < isimler.length; i++) {
            double farkCalisma = calismaSaati[i] - yeniCalisma;
            double farkUyku    = uykuSaati[i] - yeniUyku;
            // Pisagor: hipotenüs = karekök(a² + b²)
            uzakliklar[i] = Math.sqrt(farkCalisma * farkCalisma + farkUyku * farkUyku);
            System.out.println(isimler[i] + " ile uzaklık: " + uzakliklar[i]);
        }

        //2. ADIM: en yakın k kişiyi bul ve oylarını say

        boolean[] secildi = new boolean[isimler.length];   // aynı kişiyi iki kez seçmeyelim
        int gecenOyu = 0;
        int kalanOyu = 0;

        System.out.println();
        System.out.println("En yakın " + k + " komşu:");

        for (int tur = 0; tur < k; tur++) {

            // Ders 1'deki gibi: "en iyiyi" (burada en küçük uzaklığı) ara ve tut
            int enYakin = -1;
            double enKucukUzaklik = Double.MAX_VALUE;

            for (int i = 0; i < isimler.length; i++) {
                if (secildi[i] == false) {
                    if (uzakliklar[i] < enKucukUzaklik) {
                        enKucukUzaklik = uzakliklar[i];
                        enYakin = i;
                    }
                }
            }

            secildi[enYakin] = true;

            String durum;
            if (gectiMi[enYakin] == 1) {
                durum = "GEÇTİ";
                gecenOyu++;
            } else {
                durum = "KALDI";
                kalanOyu++;
            }
            System.out.println("  " + isimler[enYakin] + " (uzaklık " + enKucukUzaklik + ") -> " + durum);
        }

        //3. ADIM: çoğunluk kazanır

        System.out.println();
        System.out.println("Oylar: GEÇER = " + gecenOyu + ", KALIR = " + kalanOyu);

        if (gecenOyu > kalanOyu) {
            System.out.println("Tahmin: yeni öğrenci GEÇER");
        } else {
            System.out.println("Tahmin: yeni öğrenci KALIR");
        }

        klavye.close();
    }
}

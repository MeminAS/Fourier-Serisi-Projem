import java.util.Scanner;

public class ML_FirstLevel {

    public static void main(String[] args) {

        //VERİ KISMI

        double[] saatler = {1, 2, 2.5, 3,3.5, 4, 5, 5.5, 6, 7, 8};
        int[] gectiMi    = {0, 0, 0, 0,0,1, 1, 1, 1, 1, 1};
        double enIyiSinir = 0;
        int enAzHata = Integer.MAX_VALUE;

        //ÖĞRENME KISMI

        for (double sinir = 0; sinir <= 10; sinir += 0.1) {
            int hata = 0;
            for (int i = 0; i < saatler.length; i++) {
                int tahmin;
                if (saatler[i] >= sinir) {
                    tahmin = 1;
                } else {
                    tahmin = 0;
                }
                if (tahmin != gectiMi[i]) {
                    hata++;                                 // yanlış bildiysek hata say
                }
            }
            if (hata < enAzHata) {                          // daha iyi bir sınır bulduk
                enAzHata = hata;
                enIyiSinir = sinir;
            }
        }

        System.out.println("Öğrenilen sınır: " + enIyiSinir + " saat");
        System.out.println("Eğitim verisinde hata sayısı: " + enAzHata);

        //TAHMİN KISMI: klavyeden 4 öğrencinin saatini al

        Scanner klavye = new Scanner(System.in);
        klavye.useLocale(java.util.Locale.US);   // ondalık sayıyı nokta ile yaz

        for (int k = 1; k <= 4; k++) {
            System.out.print(k + ". öğrencinin çalışma saatini gir: "); // sırasıyla 4 adet sayı giriyoruz
            double s = klavye.nextDouble();      
            if (s >= enIyiSinir) {
                System.out.println(s + " saat çalışan öğrenci -> GEÇER");
            } else {
                System.out.println(s + " saat çalışan öğrenci -> KALIR");
            }
        }

        klavye.close();
    }
}

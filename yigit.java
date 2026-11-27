public class yigit {

    // Soruda istenen Türkçe metotlara sahip özel Stack (Yığıt) sınıfı
    static class Stack {
        private int[] dizi;
        private int ust;
        private int kapasite;

        public Stack(int kapasite) {
            this.kapasite = kapasite;
            this.dizi = new int[kapasite];
            this.ust = -1;
        }

        // Varsayılan kapasiteli kurucu metot
        public Stack() {
            this(100);
        }

        public void ekle(int veri) {
            if (ust < kapasite - 1) {
                dizi[++ust] = veri;
            }
        }

        public int cikar() {
            if (!bosmu()) {
                return dizi[ust--];
            }
            throw new RuntimeException("Yığıt boş!");
        }

        public int tepe() {
            if (!bosmu()) {
                return dizi[ust];
            }
            throw new RuntimeException("Yığıt boş!");
        }

        public boolean bosmu() {
            return ust == -1;
        }
    }

    // Soru-3'teki birleştirme metodu
    public static Stack siralibirlestir(Stack A, Stack B) {
        Stack gecici = new Stack();
        Stack sonuc = new Stack();

        while (!A.bosmu() && !B.bosmu()) {
            if (A.tepe() < B.tepe()) {
                gecici.ekle(A.cikar());
            } else {
                gecici.ekle(B.cikar());
            }
        }

        while (!A.bosmu()) {
            gecici.ekle(A.cikar());
        }

        while (!B.bosmu()) {
            gecici.ekle(B.cikar());
        }

        while (!gecici.bosmu()) {
            sonuc.ekle(gecici.cikar());
        }

        return sonuc;
    }

    // Programı başlatan ana metot
    public static void main(String[] args) {
        Stack A = new Stack();
        Stack B = new Stack();

        // En küçük eleman en üstte olacak şekilde A yığıtını doldur (Üst -> Alt: 1, 4, 7)
        A.ekle(7);
        A.ekle(4);
        A.ekle(1);

        // En küçük eleman en üstte olacak şekilde B yığıtını doldur (Üst -> Alt: 2, 5, 8)
        B.ekle(8);
        B.ekle(5);
        B.ekle(2);

        // İki yığıtı birleştir
        Stack birlesmisYigit = siralibirlestir(A, B);

        // Sonucu ekrana yazdır
        System.out.println("Birleştirilmiş Sıralı Yığıt (En üstten en alta):");
        while (!birlesmisYigit.bosmu()) {
            System.out.print(birlesmisYigit.cikar() + " ");
        }
    }
}
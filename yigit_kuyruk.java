import java.util.LinkedList;
import java.util.Queue;
import java.util.Stack;

public class yigit_kuyruk {

    public static void besIleBolunenleriTersCevir(Queue<Integer> kuyruk) {
        Stack<Integer> yigit = new Stack<>();
        int elemanSayisi = kuyruk.size();

        // 1. Tur: 5'e bölünenleri yığıta at ve kuyruk sırasını koru
        for (int i = 0; i < elemanSayisi; i++) {
            int numara = kuyruk.remove(); // Front'tan eleman çıkar
            if (numara % 5 == 0) {
                yigit.push(numara);
            }
            kuyruk.add(numara); // Elemanı tekrar Rear'a ekle
        }

        // 2. Tur: 5'e bölünenlerin yerine yığıttan ters sırada eleman yerleştir
        for (int i = 0; i < elemanSayisi; i++) {
            int numara = kuyruk.remove();
            if (numara % 5 == 0) {
                kuyruk.add(yigit.pop());
            } else {
                kuyruk.add(numara);

            System.out.println(yigit);
            }
        }
    }

    public static void main(String[] args) {
        Queue<Integer> kuyruk = new LinkedList<>();
        kuyruk.add(3);
        kuyruk.add(10);
        kuyruk.add(7);
        kuyruk.add(15);
        kuyruk.add(8);
        kuyruk.add(20);
        kuyruk.add(1);

        System.out.println("Önce : " + kuyruk);
        besIleBolunenleriTersCevir(kuyruk);
        System.out.println("Sonra: " + kuyruk);

    }
}
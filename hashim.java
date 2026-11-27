public class hashim {
    private Integer[] table;
    private int m;      // tablo boyutu
    private int size;   // eleman sayısı

    public hashim(int m) {
        this.m = m;
        this.table = new Integer[m]; // m hücreli diziyi oluturma
    }

    private int hash(int key) {
        return key % m; // değer bulma
    }

    public void insert(int key) { // eleman ekleme
        if (size == m) {
            System.out.println("Tablo dolu, " + key + " eklenemedi."); // tüm hücreler doluysa
            return;
        }
        int i = 0;
        int index = hash(key);
        while (table[index] != null) {          // dolu olduğu sürece
            i++;
            index = (hash(key) + i) % m;        // doğrusal yoklama ve atama kısmı
        }
        table[index] = key; // döngü bittiyse boş hücre bulundu oraya yaz
        size++;
        System.out.println(key + " -> h=" + hash(key)
                + ", " + i + " çakışma, indeks " + index);
    }

    public boolean search(int key) {
        for (int i = 0; i < m; i++) {
            int index = (hash(key) + i) % m;
            if (table[index] == null) return false; // boş hücre görünce dur
            if (table[index] == key) return true;
        }
        return false;
    }

    public void print() {
        for (int i = 0; i < m; i++) {
            System.out.println(i + ": " + (table[i] == null ? "-" : table[i]));
        }
    }

    public static void main(String[] args) {
        hashim h = new hashim(7); // 7 hücreli
        int[] keys = {10, 17, 24, 5, 3}; // 5 elemanlı
        for (int k : keys) h.insert(k);
        h.print();
        System.out.println("24 var mı? " + h.search(24));
        System.out.println("11 var mı? " + h.search(11));
    }
}
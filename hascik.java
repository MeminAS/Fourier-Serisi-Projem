public class hascik {
    public static void main(String[] args) {
        int m = 10;
        Integer[] hucre = new Integer[m];
        int[] keys = {4, 12, 34, 67};

        for (int key : keys) {
            int i = key % m;              // yerini hesapla
            while (hucre[i] != null) {    // doluysa
                i = (i + 1) % m;          // sağa kay
            }
            hucre[i] = key;               // boşsa koy
        }

        for (int y = 0; y < m; y++) {
            System.out.println(y + ": " + hucre[y]);
        }
    }
}
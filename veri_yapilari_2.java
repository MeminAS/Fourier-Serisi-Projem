public class veri_yapilari_2{
    static int binarySearch(int[] a, int key) {
        int low = 0, high = a.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;  // /2 yapınca tam sayı ksımını alır 
            if (a[mid] == key) return mid;
            if (a[mid] < key) low = mid + 1;   // sağ yarı
            else high = mid - 1;               // sol yarı
        }
        return -1;                             // bulunamadı
    }

    public static void main(String[] args) {
        int[] a = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
        System.out.println(binarySearch(a, 23)); // 5
        System.out.println(binarySearch(a, 40)); // -1
    }
}
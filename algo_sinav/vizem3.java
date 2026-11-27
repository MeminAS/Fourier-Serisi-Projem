import java.util.Scanner;
public class vizem3 {
    public static void main(String[] args) {
        Scanner klavye = new Scanner(System.in);
        System.out.println("kelime gir");
        String str1 = klavye.nextLine();
        System.out.println("kelime gir");
        String str2 = klavye.nextLine();
        
        int minUzunluk = Math.min(str1.length(),str2.length());
        for (int i = 0; i < minUzunluk; i++) { //en kısa kelime kadar döngüye giriyor
            if(str1.charAt(i)==str2.charAt(i)){
                System.out.println(str1.charAt(i) + " = "+i);
            }
        }
        System.out.println();
    }
}
import java.util.Scanner;
public class finam0 {
    static long faktoriyel(int y){              // int -> long
        if(y==0) return 1;
        return y * faktoriyel(y-1);
    }

    static void ikilik(int y){
        if(y<2){
            System.out.print(y);
            return;
        }
        ikilik(y/2);
        System.out.print(y%2);
    }

    static String ters(String kelime){
        if(kelime.length()<1) return kelime;
        return ters(kelime.substring(1)) + kelime.charAt(0);   // parantez düzeldi
    }

    public static void main(String[] args) throws InterruptedException{
        Scanner klavye = new Scanner(System.in);               
        System.out.println("bir sayı gir ve faktoriyeli hesaplansın: ");
        int y=klavye.nextInt();
        klavye.nextLine();
                                             
        if(y<0){                                               
            System.out.println("Negatif sayı girme!");
            return;
        }
        System.out.println(faktoriyel(y));
        System.out.println("binary hali: ");
        ikilik(y);

        System.out.println();

        Thread.sleep(500);
        System.out.println("Bir kelime yaz: ");                
        String kelime = klavye.nextLine();                     
        System.out.println(ters(kelime));
    }
}
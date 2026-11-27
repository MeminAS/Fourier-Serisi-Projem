import java.util.Scanner;
public class vizem1 {
    public static void main(String[] args) {
        Scanner klavye = new Scanner(System.in);
        System.out.print("Bir sayı gir piramitin boyu için  ");
        int satir = klavye.nextInt();
        for (int i = 1; i <=satir; i++){
            for(int j = 1;j<=satir-i;j++){ //mesela 1. satırda 0 boşuk 2. satırda 1 boşluk
                System.out.print(" ");
            }
            for(int k = 1;k<=2*i-1;k++){ //mesela 1. satıra 1 yıldız 2. satıra 3 yıldız
                System.out.print("*");
            }
            System.out.println();
            }

        }
    }

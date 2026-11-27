import java.util.Scanner;
public class vizem2 {
    public static void main(String[] args) {
        Scanner klavye = new Scanner(System.in);  
        System.out.println("VİZE: ");  
        double vize = klavye.nextDouble();
        System.out.println("FİNAL: ");
        double finall = klavye.nextDouble();

        double ort = (vize * 0.4)+(finall*0.6); //hesaplama yapılan kısım

        if(ort>=50&&finall>50){ //eğer ort ve final elliden büyükse geçtin
            System.out.println("GEÇTİNİZ "+ort);
        }else{
            System.out.println("GEÇEMEDİNİZ "+ort);
        }

    }
    
}

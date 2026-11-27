public class vizem4 {
    public static void main(String[] args) {
        String kelime= "kalem";
        String ters="";
        for(int i = kelime.length()-1;i>=0;i--){ //son harf zaten başta olcağı için taramaya ondan başlamaz
            ters = ters + kelime.charAt(i);
        }
        System.out.println(" sout kelime"+ters);
        }
    }


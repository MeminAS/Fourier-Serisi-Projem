import java.awt.*;
import javax.swing.*;

class CizimPaneli extends JPanel {
    int mod = 0;        // 0: boş, 1: sinyal çiz
    double T, G;        // çizilecek sinyalin periyodu ve genliği

    void sinyaliAyarla(double T, double A) {
        this.T = T;
        this.G = G;
        mod = 1;
        repaint();
    }

    void temizle() {
        mod = 0;
        repaint();
    }

    @Override
    protected void paintComponent(Graphics g0) {
        super.paintComponent(g0);
        Graphics2D g = (Graphics2D) g0;
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);

        int sol = 40, sag = 15, ust = 15, alt = 25;
        int pw = getWidth() - sol - sag;
        int ph = getHeight() - ust - alt;
        int y0 = ust + ph / 2;

        // eksenler
        g.setColor(Color.BLACK);
        g.drawLine(sol, y0, sol + pw, y0);
        g.drawLine(sol, ust, sol, ust + ph);
        g.drawString("0", sol - 12, y0 + 14);
        g.drawString("", sol + pw - 8, y0 + 14);

        // sinyal
        if (mod == 1) {
    double genlik = Math.abs(G);
    double olcek = (ph / 2.0) / (1.3 * genlik);   // 1 birim genlik kaç piksel
    double pencere = 20.0;     // ekranda görünen süre (saniye)

    // eksen yazıları
    g.setColor(Color.BLACK);
    g.drawString("+" + genlik, 2, (int) (y0 - genlik * olcek) + 4);
    g.drawString("-" + genlik, 2, (int) (y0 + genlik * olcek) + 4);
    g.drawString(pencere / 2 + " s", sol + pw / 2 - 10, y0 + 14);
    g.drawString(pencere + " s", sol + pw - 30, y0 + 14);

    // kare dalga
    g.setColor(Color.BLUE);
    g.setStroke(new BasicStroke(2f));
    int oncekiX = sol, oncekiY = 0;
    for (int i = 0; i <= pw; i++) {
        double t = pencere * i / pw;              // 0 ile pencere arasında zaman
        double u = t % T;                         // periyot içindeki konum
        double x = (u < T / 2) ? G : -G;          // ilk yarı +A, ikinci yarı -A
        int px = sol + i;
        int py = (int) (y0 - x * olcek);
        if (i > 0) g.drawLine(oncekiX, oncekiY, px, py);
        oncekiX = px;
        oncekiY = py;

            }
        }
    }
}
    

public class sistem_sinyal_proje extends JFrame {
        
  
    private void seriyi_cizdir(){
    double f, T;
    if (!mtn1.getText().isEmpty()) {
        f = Double.parseDouble(mtn1.getText());
        T = 1 / f;
    } else {
        T = Double.parseDouble(mtn2.getText());
        f = 1 / T;
    }
    double G = Double.parseDouble(mtn3.getText());

    dalgaPaneli.sinyaliAyarla(T, G);

    }
    private void donusumu_cizdir(){

    }
    private void ekrani_temizle(){
        dalgaPaneli.temizle();

    }
    
    JButton btn1,btn2,btn3;
    JLabel lbl1,lbl2,lbl3;
    JTextField mtn1,mtn2,mtn3;
    CizimPaneli dalgaPaneli = new CizimPaneli();

    sistem_sinyal_proje(){
        setLayout(null);

        btn1 = new JButton();
        btn2 = new JButton();
        btn3 = new JButton();
        mtn1 = new JTextField();
        mtn2 = new JTextField();
        mtn3 = new JTextField();
        lbl1 = new JLabel();
        lbl2 = new JLabel();
        lbl3 = new JLabel();

        mtn1.setText("");   // DÜZELTİLDİ: " " yerine boş
        mtn2.setText("");   // DÜZELTİLDİ
        mtn3.setText("");   // DÜZELTİLDİ

        mtn1.setBounds(20, 50, 52,20);
        mtn1.setBorder(new javax.swing.border.LineBorder(Color.black, 2, true));
        mtn2.setBounds(20, 81, 52,20);
        mtn2.setBorder(new javax.swing.border.LineBorder(Color.black, 2, true));
        mtn3.setBounds(20, 112, 52,20);
        mtn3.setBorder(new javax.swing.border.LineBorder(Color.black, 2, true));

        dalgaPaneli.setBounds(300, 50, 400,200); 
        dalgaPaneli.setBorder(new javax.swing.border.LineBorder(Color.CYAN, 3, true));  
        dalgaPaneli.setBackground(Color.lightGray);

        lbl1.setBounds(90,50,92,20);
        lbl1.setText("FREKANS GİR");
        lbl2.setBounds(90,81,92,20);
        lbl2.setText("PERİYOT GİR");
        lbl3.setBounds(90,112,92,20);
        lbl3.setText("GENLİK GİR");

        btn1.setBounds(20,171,200,25);
        btn1.setText("Fourier Serisini Çizdir");
        btn1.setFocusPainted(false);
        //btn1.setRolloverEnabled(false); parlama efektini kaldırma
        btn2.setBounds(20, 198,200,25);
        btn2.setText("Fourier Dönüşümünü Çizdir");
        btn2.setFocusPainted(false);
        btn3.setBounds(20,225,200,25);
        btn3.setText("Ekranı Temizle");
        btn3.setFocusPainted(false);

        btn1.addActionListener(e -> seriyi_cizdir());
        btn2.addActionListener(e -> donusumu_cizdir());   
        btn3.addActionListener(e -> ekrani_temizle());      
        


        add(mtn1);
        add(mtn2);
        add(mtn3);
        add(dalgaPaneli);
        add(btn1);
        add(btn2);
        add(btn3);
        add(lbl1);
        add(lbl2);
        add(lbl3);


    }
    public static void main(String[] args) {
        sistem_sinyal_proje proj = new sistem_sinyal_proje();
        proj.setTitle("SİSTEM VE SİNYAL İŞLEME PROJESİ");
        proj.setSize(750,400);
        proj.setLocationRelativeTo(null);
        proj.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        proj.setVisible(true);

        
    }
}
import java.awt.*;
import java.util.Locale;
import javax.swing.*;

class CizimPaneli extends JPanel {
    int mod = 0;            // 0: boş, 1: seri, 2: dönüşüm
    double T, G;            // sinyalin periyodu ve genliği
    final int N = 20;       // harmonik sayısı
    double[] a, b;          // Fourier katsayıları

    // kare dalga
    double sinyal(double t) {
        double u = t % T;
        return (u < T / 2) ? G : -G;
    }

    void katsayilariHesapla() {
        int M = 4000;                    // bir periyodu kaç parçaya bölüyoruz
        double dt = T / M;
        double w0 = 2 * Math.PI / T;
        a = new double[N + 1];
        b = new double[N + 1];
        for (int n = 0; n <= N; n++) {
            double sa = 0, sb = 0;
            for (int i = 0; i < M; i++) {
                double t = (i + 0.5) * dt;
                double x = sinyal(t);
                sa += x * Math.cos(n * w0 * t) * dt;
                sb += x * Math.sin(n * w0 * t) * dt;
            }
            a[n] = (n == 0 ? 1.0 : 2.0) / T * sa;   // a0 için 1/T, diğerleri 2/T
            b[n] = 2.0 / T * sb;
        }
    }

    void sinyaliAyarla(double T, double G) {
        this.T = T;
        this.G = G;
        katsayilariHesapla();
        mod = 1;
        repaint();
    }

    void donusumuAyarla(double T, double G) {
        this.T = T;
        this.G = G;
        katsayilariHesapla();
        mod = 2;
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

        if (mod == 2) {
            spektrumCiz(g, sol, ust, pw, ph);
            return;
        }

        // eksenleri
        g.setColor(Color.BLACK);
        g.drawLine(sol, y0, sol + pw, y0);
        g.drawLine(sol, ust, sol, ust + ph);
        g.drawString("0", sol - 12, y0 + 14);
        g.drawString("t", sol + pw - 8, y0 + 14);

        if (mod == 1) {
            double genlik = Math.abs(G);
            double olcek = (ph / 2.0) / (1.3 * genlik);   // 1 birim genlik kaç piksel
            double pencere = 10.0;                        // ekranda görünen süre (saniye)
            double w0 = 2 * Math.PI / T;

            // eksen yazıları
            g.setColor(Color.BLACK);
            g.drawString("+" + genlik, 2, (int) (y0 - genlik * olcek) + 4);
            g.drawString("-" + genlik, 2, (int) (y0 + genlik * olcek) + 4);
            g.drawString(pencere / 2 + " s", sol + pw / 2 - 10, y0 + 14);
            g.drawString(pencere + " s", sol + pw - 30, y0 + 14);

            g.setStroke(new BasicStroke(2f));
            int oncekiX = sol, oncekiYo = 0, oncekiYs = 0;
            for (int i = 0; i <= pw; i++) {
                double t = pencere * i / pw;

                double xo = sinyal(t);                    // orijinal sinyal
                double xs = a[0];                         // Fourier serisi
                for (int n = 1; n <= N; n++) {
                    xs += a[n] * Math.cos(n * w0 * t) + b[n] * Math.sin(n * w0 * t);
                }

                int px = sol + i;
                int yo = (int) (y0 - xo * olcek);
                int ys = (int) (y0 - xs * olcek);
                if (i > 0) {
                    g.setColor(Color.BLUE);               // orijinal: mavi
                    g.drawLine(oncekiX, oncekiYo, px, yo);
                    g.setColor(Color.RED);                // seri: kırmızı
                    g.drawLine(oncekiX, oncekiYs, px, ys);
                }
                oncekiX = px;
                oncekiYo = yo;
                oncekiYs = ys;
            }
        }
    }

    private void spektrumCiz(Graphics2D g, int sol, int ust, int pw, int ph) {
        int yAlt = ust + ph;            // çubukların başladığı taban çizgisi
        int xMerkez = sol + pw / 2;     // 0 Hz noktası ortada
        double f0 = 1.0 / T;

        // her harmonik için genlik |cn|
        double[] c = new double[N + 1];
        c[0] = Math.abs(a[0]);
        double max = c[0];
        for (int n = 1; n <= N; n++) {
            c[n] = Math.sqrt(a[n] * a[n] + b[n] * b[n]) / 2;
            max = Math.max(max, c[n]);
        }

        double adim = (pw / 2.0 - 10) / N;     // iki harmonik arası piksel
        double olcek = (ph - 25) / max;        // genlik -> piksel

        // eksenler
        g.setColor(Color.BLACK);
        g.setStroke(new BasicStroke(1f));
        g.drawLine(sol, yAlt, sol + pw, yAlt);
        g.drawLine(xMerkez, ust, xMerkez, yAlt);
        g.drawString("0", xMerkez - 3, yAlt + 14);
        g.drawString("-" + String.format(Locale.US, "%.1f", N * f0) + " Hz", sol, yAlt + 14);
        g.drawString("+" + String.format(Locale.US, "%.1f", N * f0) + " Hz", sol + pw - 60, yAlt + 14);
        g.drawString("|cn|", xMerkez + 5, ust + 10);

        // çubuklar: n = -N ... +N
        g.setColor(Color.RED);
        g.setStroke(new BasicStroke(2f));
        for (int n = -N; n <= N; n++) {
            int px = (int) (xMerkez + n * adim);
            int h = (int) (c[Math.abs(n)] * olcek);
            if (h < 1) continue;                  // sıfır olan harmonikleri çizme
            g.drawLine(px, yAlt, px, yAlt - h);
            g.fillOval(px - 3, yAlt - h - 3, 6, 6);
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
        double f, T;
        if (!mtn1.getText().isEmpty()) {
            f = Double.parseDouble(mtn1.getText());
            T = 1 / f;
        } else {
            T = Double.parseDouble(mtn2.getText());
            f = 1 / T;
        }
        double G = Double.parseDouble(mtn3.getText());

        dalgaPaneli.donusumuAyarla(T, G);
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

        mtn1.setText("");
        mtn2.setText("");
        mtn3.setText("");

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
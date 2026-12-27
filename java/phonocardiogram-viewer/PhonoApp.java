import java.awt.*;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import javax.sound.sampled.*;
import javax.swing.*;

public class PhonoApp extends JPanel {

    private double[] samples = new double[0];

    public static void main(String[] args) {
        

        SwingUtilities.invokeLater(() -> {
            JFrame frame = new JFrame("Phonocardiogram Monitor");
            PhonoApp panel = new PhonoApp();
            frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
            frame.setSize(800, 600); // sabit boyut
            frame.add(panel);
            frame.setVisible(true);

            // 1. Ses verisini oku
            double[] data = readWavFile("kalp_sesi.wav");

            // 2. GUI'ye veriyi gönder
            panel.setSamples(data);

            // 3. BPM hesapla
            double bpm = calculateBPM(data);
            System.out.printf("Estimated BPM: %.2f\n", bpm);
        });
    }

    // Ses örneklerini GUI'ye set et
    public void setSamples(double[] samples) {
        this.samples = samples;
        repaint();
    }

    // paintComponent = grafik çizimi
    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        if (samples.length == 0) return;

        int midY = getHeight() / 2;
        g.setColor(Color.BLUE);

        for (int i = 0; i < samples.length - 1; i++) {
            int x1 = (int) ((i / (double) samples.length) * getWidth());
            int y1 = midY - (int) (samples[i] * midY);
            int x2 = (int) (((i + 1) / (double) samples.length) * getWidth());
            int y2 = midY - (int) (samples[i + 1] * midY);
            g.drawLine(x1, y1, x2, y2);
        }
    }

    // WAV dosyası okuma (sol kanal, stereo uyumlu)
    public static double[] readWavFile(String filename) {
        try {
            AudioInputStream stream = AudioSystem.getAudioInputStream(new File(filename));
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] temp = new byte[1024];
            int bytesRead;

            while ((bytesRead = stream.read(temp)) != -1) {
                out.write(temp, 0, bytesRead);
            }

            byte[] buffer = out.toByteArray();
            ArrayList<Double> samples = new ArrayList<>();

            for (int i = 0; i < buffer.length - 3; i += 4) {
                int left = (short) ((buffer[i + 1] << 8) | (buffer[i] & 0xff));
                samples.add(left / 32768.0);
            }

            double[] result = samples.stream().mapToDouble(Double::doubleValue).toArray();

            

            return result;
        } catch (IOException | UnsupportedAudioFileException e) {
            return new double[0];
        }
    }
public static double calculateBPM(double[] samples) {
    ArrayList<Integer> peaks = new ArrayList<>();
    double threshold = 0.05;  // zaten optimize edilmiş eşik
    int minInterval = 2000;   // 2000 sample ≈ 0.045 saniye (44100 Hz için) — gerçek kalp sesi aralığı

    int lastPeak = -minInterval;

    for (int i = 1; i < samples.length - 1; i++) {
        if (samples[i] > threshold && samples[i] > samples[i - 1] && samples[i] > samples[i + 1]) {
            if (i - lastPeak >= minInterval) {
                peaks.add(i);
                lastPeak = i;
            }
        }
    }

    if (peaks.size() < 2) return 0;

    double totalInterval = 0;
    for (int i = 1; i < peaks.size(); i++) {
        totalInterval += (peaks.get(i) - peaks.get(i - 1));
    }
    double avgInterval = totalInterval / (peaks.size() - 1);
    double sampleRate = 44100.0;

    return 60.0 * sampleRate / avgInterval;
}

}

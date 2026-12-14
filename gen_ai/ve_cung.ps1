# Vẽ tấm vệt chém lửa pixel (chien_dau/vet_dao_lua.png): 6 khung 128x128 thành một hàng.
# Cung nằm bên phải tâm ô, quét từ trên (+75°) xuống dưới (-75°): khung 0-2 lưỡi đao kéo vệt dài ra,
# khung 3-5 vệt mỏng dần, nguội từ vàng trắng sang đỏ rồi tắt. Viền tối 1 px cho hợp nét pixel của game.
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging;
public static class VeCung {
    static Color Mau(double t) { // t: 0 = mép ngoài (đỏ), 1 = lõi (trắng vàng)
        if (t > 0.78) return Color.FromArgb(255, 255, 248, 210);
        if (t > 0.55) return Color.FromArgb(255, 255, 214, 92);
        if (t > 0.30) return Color.FromArgb(255, 255, 140, 40);
        return Color.FromArgb(255, 214, 58, 30);
    }
    public static void Ve(string ra) {
        int O = 128, N = 6; var bm = new Bitmap(O * N, O, PixelFormat.Format32bppArgb);
        double R = 50;
        double[] dau = { 75, 75, 75, 75, 75, 75 };          // đầu vệt (độ)
        double[] duoi = { 20, -30, -75, -75, -75, -75 };    // lưỡi đao đang ở đâu
        double[] day = { 15, 17, 18, 13, 8, 4 };            // bề dày lớn nhất (px)
        double[] nong = { 1.0, 1.0, 1.0, 0.75, 0.5, 0.3 };  // độ nóng: hạ dần thì lõi trắng biến mất
        for (int k = 0; k < N; k++) {
            int[,] o = new int[O, O]; Color[,] c = new Color[O, O];
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                double dx = x + 0.5 - O / 2.0, dy = O / 2.0 - (y + 0.5);
                double r = Math.Sqrt(dx * dx + dy * dy), g = Math.Atan2(dy, dx) * 180 / Math.PI;
                if (g > dau[k] || g < duoi[k]) continue;
                // dày nhất ở chỗ lưỡi đao vừa qua, thon về đuôi vệt
                double u = (dau[k] - g) / Math.Max(dau[k] - duoi[k], 1);  // 0 ở đầu vệt, 1 ở lưỡi đao
                double w = day[k] * (0.25 + 0.75 * Math.Pow(u, 0.7));
                if (k >= 3) w = day[k] * (0.3 + 0.7 * Math.Sin(Math.PI * Math.Min(u, 1)));
                double d = r - R;                                      // trong (âm) ra ngoài (dương)
                if (d < -w * 0.35 || d > w * 0.65) continue;
                double t = 1 - Math.Abs(d - w * 0.15) / (w * 0.5);    // lõi lệch ra ngoài cung
                t = Math.Max(0, Math.Min(1, t)) * nong[k];
                o[x, y] = 1; c[x, y] = Mau(t);
            }
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                Color m = Color.Transparent;
                if (o[x, y] == 1) m = c[x, y];
                else {
                    bool ke = false;
                    for (int j = -1; j <= 1 && !ke; j++) for (int i = -1; i <= 1; i++) {
                        int xx = x + i, yy = y + j;
                        if (xx >= 0 && yy >= 0 && xx < O && yy < O && o[xx, yy] == 1) { ke = true; break; }
                    }
                    if (ke) m = Color.FromArgb(255, 110, 20, 16);
                }
                bm.SetPixel(k * O + x, y, m);
            }
        }
        bm.Save(ra, ImageFormat.Png);
    }
}
'@
[VeCung]::Ve('D:\kiem tu\tien-kiem-hd-main\chien_dau\vet_dao_lua.png')
'xong'

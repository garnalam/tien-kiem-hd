# Vệt đao thủy mặc (chien_dau/vet_dao_muc.png): 6 khung 128x128 một hàng.
# Nét bút lông mực đen, đầu nét đậm, đuôi nét khô xơ thành sợi; mép ngoài 1-2 px lửa cam vàng (lửa chỉ ở lưỡi).
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging;
public static class VeMucSang {
    public static void Ve(string ra) {
        int O = 128, N = 6; var bm = new Bitmap(O * N, O, PixelFormat.Format32bppArgb);
        double R = 50; var rnd = new Random(7);
        // sợi lông bút: mỗi dải bán kính một độ dài khác nhau (đuôi nét xơ ra)
        double[] soi = new double[40]; for (int i = 0; i < 40; i++) soi[i] = rnd.NextDouble();
        double[] duoi = { 25, -25, -75, -75, -75, -75 };
        double[] day = { 16, 19, 21, 19, 16, 12 };
        double[] kho = { 0.0, 0.0, 0.1, 0.35, 0.6, 0.85 };   // mực khô dần: sợi đứt nhiều hơn
        double[] lua = { 1.0, 1.0, 1.0, 0.7, 0.35, 0.0 };     // lửa mép tắt dần
        for (int k = 0; k < N; k++) {
            var o = new int[O, O];
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                double dx = x + 0.5 - O / 2.0, dy = O / 2.0 - (y + 0.5);
                double r = Math.Sqrt(dx * dx + dy * dy), g = Math.Atan2(dy, dx) * 180 / Math.PI;
                if (g > 75 || g < duoi[k]) continue;
                double u = (75 - g) / Math.Max(75 - duoi[k], 1);       // 0 đầu nét, 1 chỗ lưỡi đao
                double w = day[k] * (0.35 + 0.65 * Math.Sin(Math.PI * (0.15 + 0.85 * u) * 0.95));
                double d = r - R;
                if (d < -w * 0.5 || d > w * 0.5) continue;
                double v = (d / w) + 0.5;                                 // 0 trong, 1 ngoài
                int dai = Math.Min(39, (int)(v * 39));
                // nét khô: phần đầu nét (u nhỏ) đứt thành sợi theo từng dải
                double nguong = soi[dai] * 0.55 + kho[k];
                if (u < nguong && (dai % 3 != 0 || u < nguong * 0.6)) continue;
                o[x, y] = v > 0.86 ? 2 : 1;                               // 2 = mép ngoài (lửa)
            }
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                Color m = Color.Transparent;
                double nong = 1.0 - kho[k] * 0.8;   // khung sau nguội dần: lõi trắng biến mất, còn cam đỏ
                if (o[x, y] == 1) {
                    double dx2 = x + 0.5 - O / 2.0, dy2 = O / 2.0 - (y + 0.5);
                    double v = (Math.Sqrt(dx2 * dx2 + dy2 * dy2) - (R - day[k] * 0.5)) / day[k];   // 0 trong, 1 ngoài
                    double t = (1 - Math.Abs(v - 0.62) * 1.6) * nong;
                    if (t > 0.72) m = Color.FromArgb(255, 255, 252, 228);
                    else if (t > 0.45) m = Color.FromArgb(255, 255, 224, 96);
                    else if (t > 0.18) m = Color.FromArgb(255, 255, 150, 40);
                    else m = Color.FromArgb(255, 236, 84, 32);
                } else if (o[x, y] == 2) {
                    m = lua[k] > 0.5 ? Color.FromArgb(255, 255, 236, 150) : Color.FromArgb(255, 255, 120, 40);
                }                bm.SetPixel(k * O + x, y, m);
            }
            // giọt mực văng ở đuôi nét (khung sau)
            if (k >= 2) for (int i = 0; i < 6 + k; i++) {
                double g = (60 + rnd.NextDouble() * 15) * Math.PI / 180, r = R + (rnd.NextDouble() - 0.5) * 26;
                int px = (int)(O / 2.0 + Math.Cos(g) * r), py = (int)(O / 2.0 - Math.Sin(g) * r);
                int c = rnd.Next(1, 3);
                for (int j = 0; j < c; j++) for (int ii = 0; ii < c; ii++)
                    if (px + ii < O && py + j < O && px >= 0 && py >= 0) bm.SetPixel(k * O + px + ii, py + j, Color.FromArgb(255, 255, 140, 44));
            }
        }
        bm.Save(ra, ImageFormat.Png);
    }
}
'@
[VeMucSang]::Ve('D:\kiem tu\tien-kiem-hd-main\chien_dau\vet_dao_muc.png')
'xong'

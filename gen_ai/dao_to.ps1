# Đao to bản: phóng lưỡi đao trên tấm dáng chiêu (đọc bản _goc.png) ra quanh chuôi đao, dày thêm,
# tô thép sáng + mép lưỡi sáng + viền tối 1 px; xuất tấm dùng trong game và mặt nạ lưỡi (_luoi.png).
param([string[]]$tam, [double]$dai = 1.4)
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System; using System.Drawing; using System.Drawing.Imaging; using System.Collections.Generic;
public static class DaoTo {
    static bool Thep(Color c) {
        if (c.A < 128) return false;
        int mx = Math.Max(c.R, Math.Max(c.G, c.B)), mn = Math.Min(c.R, Math.Min(c.G, c.B));
        int lum = (c.R * 3 + c.G * 6 + c.B) / 10;
        return mx - mn < 34 && Math.Abs(c.R - c.B) < 20 && lum >= 95 && lum <= 250;
    }
    static bool Vang(Color c) { return c.A >= 128 && c.R > 170 && c.G > 110 && c.B < 100 && c.R - c.B > 90; }
    public static string Lam(string vao, string ra, string mat, double dai) {
        var bm = new Bitmap(vao); int W = bm.Width, H = bm.Height, O = 150;
        var px = new Color[W, H];
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) px[x, y] = bm.GetPixel(x, y);
        bm.Dispose();
        var outp = (Color[,])px.Clone(); var mk = new bool[W, H]; int so = 0;
        for (int oy = 0; oy + O <= H; oy += O) for (int ox = 0; ox + O <= W; ox += O) {
            // lưỡi trong ô: điểm thép có >= 2 điểm thép kề
            var b = new bool[O, O]; var ds = new List<int[]>();
            for (int y = 1; y < O - 1; y++) for (int x = 1; x < O - 1; x++) {
                if (!Thep(px[ox + x, oy + y])) continue; int k = 0;
                for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) if ((i != 0 || j != 0) && Thep(px[ox + x + i, oy + y + j])) k++;
                if (k >= 2) { b[x, y] = true; ds.Add(new[] { x, y }); }
            }
            // chỉ giữ mảng thép dài, mảnh (lưỡi đao); bỏ mảng tròn đầy (cổ áo lông, cổ tay áo trắng)
            var nhan = new int[O, O]; var giuLai = new List<int[]>(); int id = 0;
            foreach (var d0 in ds) {
                if (nhan[d0[0], d0[1]] != 0) continue; id++;
                var hang = new Stack<int[]>(); hang.Push(d0); nhan[d0[0], d0[1]] = id; var mang = new List<int[]>();
                int x0 = O, x1 = 0, y0 = O, y1 = 0;
                while (hang.Count > 0) {
                    var p = hang.Pop(); mang.Add(p);
                    x0 = Math.Min(x0, p[0]); x1 = Math.Max(x1, p[0]); y0 = Math.Min(y0, p[1]); y1 = Math.Max(y1, p[1]);
                    for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) {
                        int xx = p[0] + i, yy = p[1] + j;
                        if (xx >= 0 && yy >= 0 && xx < O && yy < O && b[xx, yy] && nhan[xx, yy] == 0) { nhan[xx, yy] = id; hang.Push(new[] { xx, yy }); }
                    }
                }
                int dai_m = Math.Max(x1 - x0 + 1, y1 - y0 + 1); double day_m = (double)mang.Count / ((x1 - x0 + 1) * (y1 - y0 + 1));
                if (dai_m >= 14 && (day_m < 0.5 || dai_m >= 24)) giuLai.AddRange(mang);
            }
            b = new bool[O, O]; ds = giuLai; foreach (var d in ds) b[d[0], d[1]] = true;
            if (ds.Count < 12) continue;
            // chuôi: điểm lưỡi gần màu vàng (chuôi, khuy đao) nhất; không có thì điểm lưỡi gần tâm người nhất
            double ax = 0, ay = 0, n = 0;
            foreach (var d in ds) {
                bool gan = false;
                for (int j = -2; j <= 2 && !gan; j++) for (int i = -2; i <= 2; i++) {
                    int xx = d[0] + i, yy = d[1] + j;
                    if (xx >= 0 && yy >= 0 && xx < O && yy < O && Vang(px[ox + xx, oy + yy])) { gan = true; break; }
                }
                if (gan) { ax += d[0]; ay += d[1]; n++; }
            }
            if (n == 0) { double best = 1e9; foreach (var d in ds) { double dd = Math.Pow(d[0] - 75, 2) + Math.Pow(d[1] - 80, 2); if (dd < best) { best = dd; ax = d[0]; ay = d[1]; } } n = 1; }
            else { ax /= n; ay /= n; }
            // phóng ngược: mỗi điểm đích lấy điểm nguồn (đích - chuôi)/dai, rồi dày thêm 1 điểm
            var moi = new bool[O, O]; var lum = new int[O, O];
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                int sx = (int)Math.Round(ax + (x - ax) / dai), sy = (int)Math.Round(ay + (y - ay) / dai);
                if (sx >= 0 && sy >= 0 && sx < O && sy < O && b[sx, sy]) { moi[x, y] = true; var c = px[ox + sx, oy + sy]; lum[x, y] = (c.R * 3 + c.G * 6 + c.B) / 10; }
            }
            var day = (bool[,])moi.Clone();
            for (int y = 1; y < O - 1; y++) for (int x = 1; x < O - 1; x++)
                if (!moi[x, y] && (moi[x + 1, y] || moi[x - 1, y] || moi[x, y + 1] || moi[x, y - 1])) { day[x, y] = true; lum[x, y] = 150; }
            for (int y = 0; y < O; y++) for (int x = 0; x < O; x++) {
                if (!day[x, y]) continue;
                // mép ngoài của lưỡi (giáp nền) sáng trắng như lưỡi bén, thân lưỡi thép xanh nhạt
                bool mep = false;
                for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { int xx = x + i, yy = y + j; if (xx < 0 || yy < 0 || xx >= O || yy >= O || !day[xx, yy]) mep = true; }
                int v = Math.Min(255, 130 + lum[x, y] / 2);
                outp[ox + x, oy + y] = mep ? Color.FromArgb(255, 248, 250, 255) : Color.FromArgb(255, v - 18, v - 8, Math.Min(255, v + 6));
                mk[ox + x, oy + y] = true; so++;
            }
            // viền tối quanh lưỡi chỗ giáp nền trong suốt
            for (int y = 1; y < O - 1; y++) for (int x = 1; x < O - 1; x++) {
                if (day[x, y] || px[ox + x, oy + y].A >= 128) continue;
                if (day[x + 1, y] || day[x - 1, y] || day[x, y + 1] || day[x, y - 1]) { outp[ox + x, oy + y] = Color.FromArgb(255, 30, 22, 28); mk[ox + x, oy + y] = true; }
            }
        }
        var ob = new Bitmap(W, H, PixelFormat.Format32bppArgb); var mb = new Bitmap(W, H, PixelFormat.Format32bppArgb);
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { ob.SetPixel(x, y, outp[x, y]); if (mk[x, y]) mb.SetPixel(x, y, Color.White); }
        ob.Save(ra, ImageFormat.Png); mb.Save(mat, ImageFormat.Png);
        return so.ToString();
    }
}
'@
foreach ($t in $tam) {
    $goc = $t -replace '\.png$', '_goc.png'
    if (-not (Test-Path $goc)) { Copy-Item $t $goc }   # bản gốc PixelLab giữ bên cạnh
    $n = [DaoTo]::Lam($goc, $t, ($t -replace '\.png$', '_luoi.png'), $dai)
    "$(Split-Path $t -Leaf): $n điểm lưỡi"
}

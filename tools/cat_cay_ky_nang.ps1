# Cat hinh cay ky nang cho 10 phai: gen_ai/dau_vao/ui/cay_ky_nang/{A,B,C,D,E}_*.png -> gen_ai/ui/cay_ky_nang/do_moi/phai/
#   powershell -ExecutionPolicy Bypass -File tools/cat_cay_ky_nang.ps1
# o_<phai>.png     luoi (co "o_" vi Windows cam ten con.png)
#                   5x6 o 68x68: hang 0 chieu nam, 1 chieu nu, 2 bien chieu trai, 3 bien chieu phai, 4 nang cao trai, 5 nang cao phai
# tranh_<phai>_<trai|phai>_<nam|nu>.png (512) va .jpg (ban nhe cho demo) ; nen_<nuoc>.png (640x360)
# mua_<phai>_<nam|nu>.png  dai 5 don danh huong trai, da xen sat; kem phai.json
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;using System.Drawing;using System.Drawing.Drawing2D;using System.Drawing.Imaging;using System.Collections.Generic;using System.Linq;using System.Runtime.InteropServices;
public class Cat{
 public class A{public int W,H;public byte[] D;
  public A(int w,int h){W=w;H=h;D=new byte[w*h*4];}
  public A(string p){using(var b=new Bitmap(p))using(var c=new Bitmap(b.Width,b.Height,PixelFormat.Format32bppArgb)){using(var g=Graphics.FromImage(c)){g.CompositingMode=CompositingMode.SourceCopy;g.DrawImage(b,new Rectangle(0,0,b.Width,b.Height),0,0,b.Width,b.Height,GraphicsUnit.Pixel);}W=c.Width;H=c.Height;D=new byte[W*H*4];var l=c.LockBits(new Rectangle(0,0,W,H),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);Marshal.Copy(l.Scan0,D,0,D.Length);c.UnlockBits(l);}}
  public Bitmap B(){var c=new Bitmap(W,H,PixelFormat.Format32bppArgb);var l=c.LockBits(new Rectangle(0,0,W,H),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);Marshal.Copy(D,0,l.Scan0,D.Length);c.UnlockBits(l);return c;}
  public void Luu(string p){using(var b=B())b.Save(p,ImageFormat.Png);}
  public void Jpg(string p,long q){using(var b=B())using(var e=new EncoderParameters(1)){e.Param[0]=new EncoderParameter(System.Drawing.Imaging.Encoder.Quality,q);b.Save(p,ImageCodecInfo.GetImageEncoders().First(x=>x.MimeType=="image/jpeg"),e);}}
  public void Dan(A s,int x,int y){for(int j=0;j<s.H;j++)Array.Copy(s.D,j*s.W*4,D,((y+j)*W+x)*4,s.W*4);}
  public A Vung(int x,int y,int w,int h){var r=new A(w,h);for(int j=0;j<h;j++)Array.Copy(D,((y+j)*W+x)*4,r.D,j*w*4,w*4);return r;}
  // thu nho lay trung binh vung, roi lam net nhe
  public A Thu(double x,double y,double w,double h,int nw,int nh,double net){var f=new double[nw*nh*3];for(int j=0;j<nh;j++)for(int i=0;i<nw;i++){double x0=x+w*i/nw,x1=x+w*(i+1)/nw,y0=y+h*j/nh,y1=y+h*(j+1)/nh,t=0;var s=new double[3];for(int v=(int)y0;v<y1&&v<H;v++)for(int u=(int)x0;u<x1&&u<W;u++){double a=(Math.Min(x1,u+1)-Math.Max(x0,u))*(Math.Min(y1,v+1)-Math.Max(y0,v));if(a<=0)continue;t+=a;for(int q=0;q<3;q++)s[q]+=a*D[(v*W+u)*4+q];}for(int q=0;q<3;q++)f[(j*nw+i)*3+q]=s[q]/t;}
   var r=new A(nw,nh);for(int j=0;j<nh;j++)for(int i=0;i<nw;i++){for(int q=0;q<3;q++){double c=f[(j*nw+i)*3+q],m=0;int n=0;foreach(var d in new[]{new[]{1,0},new[]{-1,0},new[]{0,1},new[]{0,-1}}){int u=i+d[0],v=j+d[1];if(u<0||v<0||u>=nw||v>=nh)continue;m+=f[(v*nw+u)*3+q];n++;}c+=net*(c-m/n);r.D[(j*nw+i)*4+q]=(byte)Math.Max(0,Math.Min(255,c+.5));}r.D[(j*nw+i)*4+3]=255;}return r;}
 }
 static int[][] Doan(A a,bool cot,int so){int n=cot?a.W:a.H,m=cot?a.H:a.W;var s=new int[n];for(int i=0;i<n;i++){var t=new int[m];for(int j=0;j<m;j++){int k=cot?(j*a.W+i)*4:(i*a.W+j)*4;t[j]=a.D[k]+a.D[k+1]+a.D[k+2];}Array.Sort(t);s[i]=t[m/2];}
  var z=(int[])s.Clone();Array.Sort(z);double ng=z[2]+(Math.Min(z[n/2],z[2]+60)-z[2])*.5;int d=0,c=n-1;while(s[d]<=ng)d++;while(s[c]<=ng)c--;
  // be rong mot o: lay doan dai nhat khong bi sang toi xen vao
  var dai=new List<int>();int st=-1;for(int i=0;i<=n;i++){bool on=i<n&&s[i]>ng;if(on&&st<0)st=i;if(!on&&st>=0){dai.Add(i-st);st=-1;}}double gon=(c-d+1)/(double)so;int w=dai.Where(v=>v<gon).DefaultIfEmpty((int)(gon*.95)).Max();
  return Enumerable.Range(0,so).Select(i=>new[]{(int)Math.Round(d+i*(c+1-d-w)/(double)(so-1)),w}).ToArray();}
 public static string Bang(string p,int cot,A luoi,int hang,bool mot){var a=new A(p);var X=Doan(a,true,cot);var Y=Doan(a,false,2);int w=X[0][1];if(Math.Abs(Y[0][1]-w)>14){Y=new[]{new[]{(a.H-2*w-22)/2,w},new[]{(a.H-2*w-22)/2+w+22,w}};}
  for(int j=0;j<2;j++)for(int i=0;i<cot;i++)luoi.Dan(a.Thu(X[i][0]+5,Y[j][0]+5,w-10,Y[j][1]-10,68,68,.35),i*68,(hang+j)*68);return w+"x"+Y[0][1]+" tai "+X[0][0]+","+Y[0][0];}
 public static int[] Dai(string p,int cot,int hang,int[] lay,string ra){var a=new A(p);int w=a.W/cot,h=a.H/hang,x0=w,x1=0,y0=h,y1=0;foreach(int r in lay)for(int y=0;y<h;y++)for(int x=0;x<a.W;x++)if(a.D[((r*h+y)*a.W+x)*4+3]>8){int u=x%w;x0=Math.Min(x0,u);x1=Math.Max(x1,u);y0=Math.Min(y0,y);y1=Math.Max(y1,y);}
  // giu tam o ngang o giua
  int k=Math.Max(w/2-x0,x1+1-w/2);x0=w/2-k;int nw=2*k,nh=y1-y0+1;var o=new A(nw*cot,nh*lay.Length);for(int r=0;r<lay.Length;r++)for(int c=0;c<cot;c++)for(int y=0;y<nh;y++)for(int x=0;x<nw;x++){int sx=x0+x;if(sx<0||sx>=w)continue;Array.Copy(a.D,((lay[r]*h+y0+y)*a.W+c*w+sx)*4,o.D,((r*nh+y)*o.W+c*nw+x)*4,4);}o.Luu(ra);int ch=0;for(int y=0;y<nh;y++)for(int x=0;x<nw;x++)if(o.D[(y*o.W+x)*4+3]>128)ch=y+1;return new[]{nw,nh,ch};}
}
'@
$Goc = Split-Path $PSScriptRoot; $Vao = "$Goc\gen_ai\dau_vao\ui\cay_ky_nang"; $Moi = "$Goc\gen_ai\ui\cay_ky_nang\do_moi"; $Ra = "$Moi\phai"
New-Item -ItemType Directory -Force $Ra | Out-Null
$ma = [ordered]@{ kiem = 'kim_kiem_nam', 'kim_kiem'; thuong = 'kim_giao', 'kim_giao_nu'; cung = 'moc_cung', 'moc_cung_nu'; con = 'moc_gay_nam', 'moc_gay'; truong = 'thuy_truong', 'thuy_truong_nu'
  quat = 'thuy_quat_nam', 'thuy_quat'; dao = 'hoa_dai_dao', 'hoa_dai_dao_nu'; tieu = 'hoa_tieu4_nam', 'hoa_tieu4'; riu = 'tho_riu', 'tho_riu_nu'; dan = 'tho_dan_nam', 'tho_dan_nu' }
$kq = [ordered]@{}
foreach ($p in $ma.Keys) {
  $l = New-Object Cat+A 340, 408
  if ($p -eq 'kiem') {
    foreach ($h in 0, 1) { for ($i = 1; $i -le 5; $i++) { $a = New-Object Cat+A "$Goc\ui\hud\kn_kiem_$(('nam','nu')[$h])_$i.png"; $c = [math]::Round($a.W * .075); $l.Dan($a.Thu($c, $c, $a.W - 2 * $c, $a.H - 2 * $c, 68, 68, 0), ($i - 1) * 68, $h * 68) } }
    $a = New-Object Cat+A "$Moi\bien_chieu.png"; $xs = 15, 104, 192, 280, 370, 17, 104, 190, 277, 364
    for ($i = 0; $i -lt 10; $i++) { $h = [math]::Floor($i / 5); $l.Dan($a.Vung($xs[$i] + 2, (17, 153)[$h] + 2, 68, 68), ($i % 5) * 68, (2 + $h) * 68) }
  } else { "A $p " + [Cat]::Bang("$Vao\A_$p.png", 5, $l, 0, $true); "B $p " + [Cat]::Bang("$Vao\B_$p.png", 5, $l, 2, $true) }
  "C $p " + [Cat]::Bang("$Vao\C_$p.png", 4, $l, 4, $true)
  $l.Luu("$Ra\o_$p.png")
  foreach ($k in 'trai', 'phai') { foreach ($g in 'nam', 'nu') { $f = "$Vao\D_${p}_${k}_$g.png"; if (Test-Path $f) { $a = New-Object Cat+A $f; $t = $a.Thu(0, 0, $a.W, $a.H, 512, 512, .25); $t.Luu("$Ra\tranh_${p}_${k}_$g.png"); $t.Jpg("$Ra\tranh_${p}_${k}_$g.jpg", 90) } else { "THIEU D_${p}_${k}_$g" } } }
  if ($p -ne 'kiem') { foreach ($h in 0, 1) { $m = $ma[$p][$h]; $gd = Get-Content "$Goc\chien_dau\${m}_combo.gd" -Raw; $cot = [int][regex]::Match($gd, 'const COT := (\d+)').Groups[1].Value
      $gio = [regex]::Matches($gd, '\{gio = \[([^\]]+)\]') | ForEach-Object { , @($_.Groups[1].Value -split ', ' | ForEach-Object { [double]$_ }) }
      $o = [Cat]::Dai("$Goc\chien_dau\${m}_combo.png", $cot, 20, @(0, 1, 12, 2, 9), "$Ra\mua_${p}_$(('nam','nu')[$h]).png")
      $kq["${p}_$(('nam','nu')[$h])"] = @{ cot = $cot; w = $o[0]; cao = $o[1]; chan = $o[2]; gio = @(0, 1, 12, 2, 9 | ForEach-Object { , $gio[$_] }) } } }
}
foreach ($n in 'moc', 'thuy', 'hoa', 'tho') { $a = New-Object Cat+A "$Vao\E_nen_$n.png"; $a.Thu(0, 0, $a.W, $a.H, 640, 360, 0).Luu("$Ra\nen_$n.png") }
$i = 0; $gd = Get-Content "$Goc\chien_dau\kim_kiem_kn.gd" -Raw
$kq['kiem_nu'] = @([regex]::Matches($gd, '\{cot = (\d+), mot = \d+, cao = (\d+), chan = (\d+), gio = \{trai = \[([^\]]+)\]') | ForEach-Object { $i++; $a = [Drawing.Image]::FromFile("$Goc\chien_dau\kim_kiem_kn$i.png"); $c = [int]$_.Groups[1].Value
    @{ cot = $c; w = $a.Width / $c; cao = [int]$_.Groups[2].Value; chan = [int]$_.Groups[3].Value; gio = @($_.Groups[4].Value -split ', ' | ForEach-Object { [double]$_ }) }; $a.Dispose() })
[IO.File]::WriteAllText("$Ra\phai.js", 'const MUA=' + ($kq | ConvertTo-Json -Depth 6 -Compress) + ';')
"{0:n1} MB" -f ((Get-ChildItem $Ra | Measure-Object Length -Sum).Sum / 1MB)

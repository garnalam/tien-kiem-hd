"""Gop prompt + anh ref cua mot vung thanh mot file HTML de chep sang ChatGPT.

Goi: py -I tools/lam_html_map.py gen_ai/ban_do/kim/map_kim.json "Vùng Kim"
Can chay tools/ghep_ref_map.ps1 truoc de co thu muc ref/.
"""
import base64, html, json, pathlib, sys

nguon = pathlib.Path(sys.argv[1])
ten_vung = sys.argv[2]
du = json.loads(nguon.read_text(encoding="utf-8"))
goc = nguon.parent
e = html.escape

SUA = [
    ("Góc nhìn sai (nhìn ngang hoặc nhìn thẳng từ trên)", "Wrong camera. Redraw with exactly the camera of panel A: high three-quarter top-down view looking north, so we see the tops and the front faces of objects. Keep the same map content."),
    ("Quá mượt, không ra pixel", "Too smooth. Redraw as crisp pixel art with bigger visible pixels and fewer colours, exactly like panel A."),
    ("Nhân vật quá to", "The character is too big. Make the character small, about two floor tiles tall, like in panel A, so the map looks large and walkable."),
    ("Có chữ hoặc số", "Remove all text, letters and numbers. Keep everything else the same."),
    ("Bắt chước ảnh B (màu cũ, phẳng)", "Do not copy the look of panel B. Keep its layout idea only, but redraw everything in the HD-2D style of panel A with depth, light and shadows."),
    ("Rối, không thấy đường đi", "Too busy. Keep a clear open walkable area in the middle and clear paths to the exits; move decoration to the edges."),
]

anh = {}
nhom_html = {}
bang = []
for m in du["map"]:
    tep = goc / "ref" / "jpg" / f"{m['id']}.jpg"
    anh[m["id"]] = base64.b64encode(tep.read_bytes()).decode()
    prompt = m["prompt"] if m["id"].startswith("00") else du["chung"] + m["prompt"] + du["luat"]
    so = m["id"][:2]
    thong_tin = "".join(
        f"<dt>{k}</dt><dd>{e(m[v])}</dd>"
        for k, v in [("Loại", "loai"), ("Cấp", "cap"), ("Vị trí", "vi_tri"), ("Nối với", "noi"), ("Trong truyện", "truyen"), ("Quái, sự kiện", "quai")]
        if m.get(v)
    )
    the = (
        f'<article id="m{so}"><header><h2>{so}. {e(m["ten"])}</h2>'
        f'<label><input type="checkbox" data-x="{m["id"]}"> Đã xong</label></header>'
        f'<div class="than"><div class="trai"><figure><a href="ref/{m["id"]}.png" target="_blank" title="Bấm để mở ảnh to">'
        f'<img data-a="{m["id"]}" alt="Ảnh ref {e(m["ten"])}" loading="lazy"></a>'
        f'<div class="nut"><button class="anh" data-a="{m["id"]}">1. Chép ảnh ref</button>'
        f'<a class="tai" href="ref/{m["id"]}.png" download>Tải ảnh</a></div></figure>'
        f'<dl>{thong_tin}</dl></div>'
        f'<div><button class="chep">2. Chép prompt</button><pre>{e(prompt)}</pre></div></div></article>'
    )
    nhom_html.setdefault(m["nhom"], []).append(the)
    bang.append(
        f'<tr><td>{so}</td><td><a href="#m{so}" data-den="{e(m["nhom"])}">{e(m["ten"])}</a></td>'
        f'<td>{e(m["loai"])}</td><td>{e(m["cap"])}</td><td>{e(m["noi"])}</td></tr>'
    )

nav = "".join(f'<button data-m="{e(n)}">{e(n)}</button>' for n in ["Danh sách"] + du["nhom"])
sua = "".join(f'<li><span>{e(a)}</span><button data-t="{e(b)}">Chép câu sửa</button></li>' for a, b in SUA[:-1] + [tuple(x) for x in du.get("sua_vung", [])] + SUA[-1:])
muc = "".join(f'<section data-n="{e(n)}">{"".join(nhom_html.get(n, []))}</section>' for n in du["nhom"])
danh_sach = (
    f'<section data-n="Danh sách"><article><h2>Danh sách map {e(ten_vung)}</h2>'
    f'<p>{du["gioi_thieu"]}</p>'
    "<p><b>Cách dùng:</b> mở ChatGPT, bấm <b>1. Chép ảnh ref</b> rồi dán vào ô chat (Ctrl+V), "
    "bấm <b>2. Chép prompt</b> rồi dán tiếp và gửi. Nếu không chép được ảnh thì bấm <b>Tải ảnh</b> rồi kéo vào.</p>"
    "<p><b>Ảnh ref gồm:</b> A là ảnh chụp trong game để giữ phong cách và góc máy; B là bản đồ cũ trong kho, chỉ lấy bố cục; "
    "C là nhân vật của vùng có liên quan, để làm thước đo kích thước.</p>"
    '<table><thead><tr><th>#</th><th>Map</th><th>Loại</th><th>Cấp</th><th>Nối với</th></tr></thead>'
    f'<tbody>{"".join(bang)}</tbody></table></article></section>'
)

trang = f"""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prompt map {e(ten_vung)}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#12111d;color:#e6e2f2;font:16px/1.5 system-ui,"Segoe UI",sans-serif}}
.tren{{position:sticky;top:0;z-index:2;background:#12111df5;border-bottom:1px solid #35324f;padding:12px 20px}}
.tren h1{{font-size:18px;margin:0 0 8px}}nav{{display:flex;flex-wrap:wrap;gap:6px}}
button,.tai{{font:inherit;font-size:14px;color:#e6e2f2;background:#26243c;border:1px solid #4a4668;border-radius:6px;padding:6px 12px;cursor:pointer;text-decoration:none;display:inline-block}}
button:hover,.tai:hover{{background:#34314f}}button:focus-visible,a:focus-visible{{outline:2px solid #f3c45c;outline-offset:2px}}
nav button[aria-pressed=true]{{background:#f3c45c;color:#1a1626;border-color:#f3c45c}}
main{{max-width:1240px;margin:0 auto;padding:20px}}section{{display:none}}section.hien{{display:block}}
article{{scroll-margin-top:120px;background:#1b1a2b;border:1px solid #35324f;border-radius:8px;padding:16px;margin-bottom:20px}}article.xong{{opacity:.5}}
header{{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:12px}}h2{{font-size:18px;margin:0 0 8px}}label{{white-space:nowrap;cursor:pointer}}
.than{{display:grid;grid-template-columns:440px minmax(0,1fr);gap:20px}}figure{{margin:0 0 12px}}
figure img{{display:block;width:100%;background:#0a0a12;border:1px solid #35324f;border-radius:6px;image-rendering:auto}}
.nut{{display:flex;gap:8px;margin-top:8px}}.nut button{{flex:1}}
.anh,.chep{{background:#f3c45c;color:#1a1626;border-color:#f3c45c;font-weight:600}}.anh:hover,.chep:hover{{background:#ffd98a}}.chep{{font-size:16px;padding:10px 24px}}
pre{{white-space:pre-wrap;background:#12111d;border-radius:6px;padding:12px;max-height:520px;overflow:auto;font:13px/1.5 Consolas,monospace;margin:12px 0 0}}
dl{{margin:0;font-size:14px;display:grid;grid-template-columns:96px 1fr;gap:4px 10px}}dt{{color:#aaa5c6}}dd{{margin:0}}
p{{margin:0 0 10px}}table{{width:100%;border-collapse:collapse;font-size:14px;margin-top:12px}}th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid #35324f;vertical-align:top}}th{{color:#aaa5c6}}
a{{color:#f3c45c}}details{{margin-top:8px}}ul{{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 20px}}li{{display:flex;gap:8px;align-items:center;font-size:14px}}summary{{cursor:pointer;font-size:14px}}
@media(max-width:860px){{.than{{grid-template-columns:1fr}}}}
</style>
<div class="tren"><h1>Prompt phác thảo map {e(ten_vung)} <small id="dem"></small></h1><nav>{nav}</nav>
<details><summary>Ảnh ra chưa ổn? Câu sửa nhanh</summary><ul>{sua}</ul></details></div>
<main>{danh_sach}{muc}</main>
<script>
const ANH={json.dumps(anh)};
const KHOA={json.dumps(nguon.stem + '_')};
const $=(s,g=document)=>[...g.querySelectorAll(s)];
const bao=(b,t)=>{{b.dataset.goc??=b.textContent;b.textContent=t;clearTimeout(b.h);b.h=setTimeout(()=>b.textContent=b.dataset.goc,1600)}};
async function chepChu(b,t){{try{{await navigator.clipboard.writeText(t);bao(b,'Đã chép')}}catch{{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();const ok=document.execCommand('copy');a.remove();bao(b,ok?'Đã chép':'Không chép được, hãy bôi đen')}}}}
const png=id=>new Promise((ok,loi)=>{{const i=new Image();i.onload=()=>{{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;c.getContext('2d').drawImage(i,0,0);c.toBlob(ok,'image/png')}};i.onerror=loi;i.src='data:image/jpeg;base64,'+ANH[id]}});
async function chepAnh(b){{try{{await navigator.clipboard.write([new ClipboardItem({{'image/png':png(b.dataset.a)}})]);bao(b,'Đã chép ảnh')}}catch{{bao(b,'Không chép được, bấm Tải ảnh')}}}}
$('img[data-a]').forEach(i=>i.src='data:image/jpeg;base64,'+ANH[i.dataset.a]);
const nho={{doc(k){{try{{return localStorage.getItem(k)}}catch{{return null}}}},ghi(k,v){{try{{localStorage.setItem(k,v)}}catch{{}}}}}};
function mo(n){{$('section').forEach(s=>s.classList.toggle('hien',s.dataset.n==n));$('nav button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==n));nho.ghi(KHOA+'nhom',n)}}
document.onclick=e=>{{const l=e.target.closest('a[data-den]');if(l){{mo(l.dataset.den);return}}const b=e.target.closest('button');if(!b)return;if(b.className=='chep')chepChu(b,b.nextElementSibling.textContent);else if(b.className=='anh')chepAnh(b);else if(b.dataset.t)chepChu(b,b.dataset.t);else if(b.dataset.m){{mo(b.dataset.m);scrollTo(0,0)}}}};
function dem(){{const o=$('input[data-x]');document.getElementById('dem').textContent='· xong '+o.filter(i=>i.checked).length+' / '+o.length;o.forEach(i=>i.closest('article').classList.toggle('xong',i.checked))}}
$('input[data-x]').forEach(i=>{{i.checked=nho.doc(KHOA+''+i.dataset.x)=='1';i.onchange=()=>{{nho.ghi(KHOA+''+i.dataset.x,i.checked?'1':'0');dem()}}}});
dem();const cu=nho.doc(KHOA+'nhom'),dich=location.hash&&document.querySelector(location.hash);if(dich&&dich.closest('section')){{mo(dich.closest('section').dataset.n);setTimeout(()=>scrollTo(0,dich.getBoundingClientRect().top+scrollY-120),50)}}else mo($('section').some(s=>s.dataset.n==cu)?cu:'Danh sách');
</script></html>"""
ra = goc / f"PROMPT_{nguon.stem.upper()}.html"
ra.write_text(trang, encoding="utf-8")
print(ra, round(ra.stat().st_size / 1e6, 1), "MB")

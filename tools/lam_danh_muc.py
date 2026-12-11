"""Tao kho/danh_muc.html: xem toan bo kho (hinh dong, loc theo loai/he, phep goc, ban do)"""
import json,glob,os
K='kho'; DM=json.load(open(K+'/hinh.json',encoding='utf8'))
P=json.load(open(K+'/du_lieu/phep_ngu_hanh_goc.json',encoding='utf8'))
H=[dict(t=m['ten'],a=m['anh'],o=m['o'],n=m['anim'][0]['khung'],r=len(m['anim']),d=round(sum(m['anim'][0]['giay']),2),
        l=m['loai'],g=m['game'],h=m.get('he'),hn=m.get('he_nguon'),v=m.get('ten_viet','')) for m in DM]
BD=sorted(os.path.relpath(p,K).replace(os.sep,'/') for p in glob.glob(K+'/ban_do/*/*.png'))
UI=sorted(os.path.relpath(p,K).replace(os.sep,'/') for p in glob.glob(K+'/giao_dien/*/*.png')+glob.glob(K+'/chan_dung/*/*.png'))
html=r'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Kho tài nguyên TienKiemHD</title>
<style>
:root{--bg:#14151b;--card:#1d1f28;--txt:#e8e6df;--mo:#8a8f9c;--kim:#e8d26a;--moc:#5fd068;--thuy:#58a8ff;--hoa:#ff6a4a;--tho:#c9924e}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--txt);font:14px/1.45 system-ui,Segoe UI,sans-serif}
header{position:sticky;top:0;z-index:5;background:#101117ee;padding:10px 16px;border-bottom:1px solid #2a2c36;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
h1{font-size:17px;margin:0 10px 0 0}button{background:#262833;color:var(--txt);border:1px solid #343746;border-radius:6px;padding:4px 10px;cursor:pointer;font:inherit}
button.on{background:#3b3f52;border-color:#6b7090}.he{font-weight:600}.he[data-v=kim]{color:var(--kim)}.he[data-v=moc]{color:var(--moc)}.he[data-v=thuy]{color:var(--thuy)}.he[data-v=hoa]{color:var(--hoa)}.he[data-v=tho]{color:var(--tho)}
main{padding:16px}.luoi{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.the{background:var(--card);border-radius:8px;padding:8px;border-top:3px solid #333;display:flex;flex-direction:column;align-items:center;gap:4px}
.the[data-h=kim]{border-color:var(--kim)}.the[data-h=moc]{border-color:var(--moc)}.the[data-h=thuy]{border-color:var(--thuy)}.the[data-h=hoa]{border-color:var(--hoa)}.the[data-h=tho]{border-color:var(--tho)}
.khung{height:130px;width:100%;display:flex;align-items:center;justify-content:center;overflow:hidden}
.sp{image-rendering:pixelated;background-repeat:no-repeat}
.ten{font-size:12px;text-align:center;word-break:break-all}.ten b{display:block;font-size:13px}.nho{font-size:11px;color:var(--mo)}
table{border-collapse:collapse;width:100%}td,th{padding:6px 8px;border-bottom:1px solid #2a2c36;text-align:left;vertical-align:top}
.bd{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}.bd img{width:100%;image-rendering:pixelated;border-radius:6px;background:#000}
.an{display:none}.vai{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-bottom:18px}
.vai div{background:var(--card);border-radius:8px;padding:10px;border-left:4px solid}
</style></head><body>
<header><h1>Kho tài nguyên</h1>
<span id="tab"></span><span id="loai"></span><span id="he"></span><span id="dem" class="nho"></span></header>
<main>
<section id="s_hinh"><div class="vai">
<div style="border-color:var(--kim)"><b class="he" data-v="kim">Kim</b> · sát thương tay lớn<br><span class="nho">Bản gốc: kiếm khí, chí mạng, phản phép, giáp vàng</span></div>
<div style="border-color:var(--moc)"><b class="he" data-v="moc">Mộc</b> · khống chế, hiệu ứng khó chịu<br><span class="nho">Bản gốc: độc vụ, phong ấn, gai phản đòn, hút máu</span></div>
<div style="border-color:var(--thuy)"><b class="he" data-v="thuy">Thủy</b> · hồi máu, hỗ trợ<br><span class="nho">Bản gốc: hồi máu, giải trạng thái, hồi sinh, đóng băng</span></div>
<div style="border-color:var(--hoa)"><b class="he" data-v="hoa">Hỏa</b> · thiêu đốt theo thời gian<br><span class="nho">Bản gốc: bỏng liên tục, phá giáp, cuồng nộ, hy sinh</span></div>
<div style="border-color:var(--tho)"><b class="he" data-v="tho">Thổ</b> · đỡ đòn, khiêu khích, khiên<br><span class="nho">Bản gốc: tăng thủ, làm chậm, giữ 1 máu, sát thương theo vết thương</span></div>
</div><div class="luoi" id="luoi"></div></section>
<section id="s_phep" class="an"><p class="nho">50 phép ngũ hành gốc của 修仙炼妖传3 (đọc từ dữ liệu game). Dùng làm gốc ý tưởng cho kỹ năng.</p><table id="phep"></table></section>
<section id="s_bd" class="an"><div class="bd" id="bd"></div></section>
<section id="s_ui" class="an"><div class="luoi" id="ui"></div></section>
</main>
<script>
const H=__H__,P=__P__,BD=__BD__,UI=__UI__;
const TENLOAI={nhan_vat:'Nhân vật',npc:'NPC',quai:'Quái',hieu_ung:'Hiệu ứng phép',tkvt_doi_tuong:'Vật thể TKVT',tkvt_kien_truc:'Kiến trúc TKVT',tkvt_khac:'Khác TKVT'};
const TENHE={kim:'Kim',moc:'Mộc',thuy:'Thủy',hoa:'Hỏa',tho:'Thổ'};
const NGUON={goc:'theo dữ liệu gốc',ten:'theo tên',mat:'xem bằng mắt',mau:'đoán theo màu'};
let st={tab:'s_hinh',loai:'quai',he:''};
function nut(id,ds,k){const e=document.getElementById(id);e.innerHTML='';ds.forEach(([v,t])=>{const b=document.createElement('button');b.textContent=t;if(st[k]==v)b.className='on';b.onclick=()=>{st[k]=v;ve()};e.appendChild(b)})}
let css='';H.forEach((m,i)=>{if(m.n>1)css+=`@keyframes a${i}{to{background-position-x:-${m.o[0]*m.n}px}}`});
const s=document.createElement('style');s.textContent=css;document.head.appendChild(s);
function ve(){
 nut('tab',[['s_hinh','Hình'],['s_phep','Phép gốc'],['s_bd','Bản đồ'],['s_ui','Giao diện']],'tab');
 ['s_hinh','s_phep','s_bd','s_ui'].forEach(x=>document.getElementById(x).classList.toggle('an',x!=st.tab));
 const hinh=st.tab=='s_hinh';document.getElementById('loai').style.display=document.getElementById('he').style.display=hinh?'':'none';
 nut('loai',Object.entries(TENLOAI).map(([k,v])=>[k,v+' ('+H.filter(m=>m.l==k).length+')']),'loai');
 nut('he',[['','Mọi hệ']].concat(Object.entries(TENHE)),'he');
 if(hinh){const L=H.map((m,i)=>[m,i]).filter(([m])=>m.l==st.loai&&(!st.he||m.h==st.he));
  document.getElementById('dem').textContent=L.length+' mục';
  document.getElementById('luoi').innerHTML=L.map(([m,i])=>{const z=Math.max(1,Math.min(3,Math.floor(120/Math.max(m.o[0],m.o[1]))));
   const an=m.n>1?`animation:a${i} ${Math.max(.3,m.d)}s steps(${m.n}) infinite;`:'';
   return `<div class="the" data-h="${m.h||''}"><div class="khung"><div class="sp" style="width:${m.o[0]}px;height:${m.o[1]}px;background-image:url('${m.a}');${an}transform:scale(${z})"></div></div>
   <div class="ten"><b>${m.v||m.t.split('_').pop()}</b>${m.h?`<span class="he" data-v="${m.h}">${TENHE[m.h]}</span> <span class="nho">(${NGUON[m.hn]||''})</span><br>`:''}<span class="nho">${m.g} · ${m.n} khung × ${m.r} hàng</span><br><span class="nho">${m.a}</span></div></div>`}).join('')}
 if(st.tab=='s_phep'){document.getElementById('dem').textContent=P.length+' phép';document.getElementById('phep').innerHTML='<tr><th>Hệ</th><th>Tên</th><th>Gốc</th><th>Mô tả gốc</th></tr>'+P.map(p=>`<tr><td class="he" data-v="${p.he}">${TENHE[p.he]}</td><td>${p.ten}</td><td>${p.ten_goc}</td><td class="nho">${p.mo_ta_goc}</td></tr>`).join('')}
 if(st.tab=='s_bd'){document.getElementById('dem').textContent=BD.length+' bản đồ';const e=document.getElementById('bd');if(!e.innerHTML)e.innerHTML=BD.map(b=>`<figure style="margin:0"><img loading="lazy" src="${b}"><figcaption class="nho">${b}</figcaption></figure>`).join('')}
 if(st.tab=='s_ui'){document.getElementById('dem').textContent=UI.length+' ảnh';const e=document.getElementById('ui');if(!e.innerHTML)e.innerHTML=UI.map(b=>`<div class="the"><div class="khung"><img loading="lazy" src="${b}" style="image-rendering:pixelated;max-width:100%;max-height:120px"></div><div class="ten nho">${b}</div></div>`).join('')}
}
ve();
</script></body></html>'''
j=lambda x:json.dumps(x,ensure_ascii=False)
html=html.replace('__H__',j(H)).replace('__P__',j(P)).replace('__BD__',j(BD)).replace('__UI__',j(UI))
open(K+'/danh_muc.html','w',encoding='utf8').write(html); print('ok',len(H),len(BD),len(UI))

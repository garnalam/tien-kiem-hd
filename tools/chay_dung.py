"""Chạy một script dựng map; ảnh nguồn gen_ai không có trên máy thì tự lấy từ lịch sử git (lần lưu bb1d32761, có đủ kho hình) vào thư mục tạm.
   py -X utf8 tools/chay_dung.py tools/kim_chien_truong_co.py   (GIU_NEN=1: khỏi vẽ lại mặt đất)"""
import sys, os, subprocess, tempfile, PIL.Image as I
S=(tempfile.gettempdir() + '/tienkiem_nguon').replace('\\','/'); G=os.getcwd().replace('\\','/'); os.environ['GIT_NO_LAZY_FETCH']='1'; os.environ.setdefault('DEM',S)
def lay(p):
    if not isinstance(p,str) or os.path.exists(p): return p
    q=p.replace('\\','/'); i=q.find('gen_ai/')
    if i<0: return p
    q=q[i:]; f=S+'/nguon/'+q
    if not os.path.exists(f):
        r=subprocess.run(['git','-C',G,'show','bb1d3276179fd2144bfdcb7803a2e01ab6dc1a43:'+q],capture_output=True)
        if r.returncode: return p
        os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'wb').write(r.stdout)
    return f
_o=I.open; I.open=lambda p,*a,**k:_o(lay(p),*a,**k)
import builtins; _b=builtins.open; builtins.open=lambda p,m='r',*a,**k:_b(lay(p) if 'r' in m else p,m,*a,**k)
sys.path.insert(0,G+'/tools'); t=sys.argv[1]; sys.argv=[t,G]+sys.argv[2:]
exec(compile(_b(t,encoding='utf8').read(),t,'exec'),{'__name__':'__main__','__file__':os.path.abspath(t)})
import vung_quai; print('gan vung quai:', vung_quai.gan(G, True))       # script dựng map ghi lại cảnh từ đầu: gắn lại vùng quái (tools/vung_quai.py)

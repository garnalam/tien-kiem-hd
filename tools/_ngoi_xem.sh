# dung dang ngoi (co + khong vu khi) + ghep + anh soat: bash tools/_ngoi_xem.sh <ten>
export PYTHONIOENCODING=utf8; T=$1
~/anaconda3/python.exe -I -u tools/cuoi_ngua_lai.py $T ngoi 2>&1 | grep -v "^  cho" | tail -6 && ~/anaconda3/python.exe -I -u tools/cuoi_ngua_lai.py $T ghep && ~/anaconda3/python.exe -I -c "
import sys; sys.path.insert(0,'tools'); import vu_khi_lung as v, numpy as np
from PIL import Image
t='$T'; o=Image.new('RGBA',(160*12,176),(70,85,65,255))
for i,h in enumerate(['south','east','north']):
  o.alpha_composite(Image.open(f'gen_ai/cuoi_ngua/cu_1412/ghep/{t}_{h}.png'),(i*160,0))
  co,kh=v.mo(f'gen_ai/cuoi_ngua/ghep/{t}_{h}.png'),v.mo(f'gen_ai/cuoi_ngua/ghep_kvk/{t}_{h}.png'); vk,g,tr=v.tach_vu_khi(co,kh,h)
  for j,x in enumerate((co,kh,vk)): o.alpha_composite(Image.fromarray(x.astype(np.uint8)),(480+j*480+i*160,0))
o.save('C:/Users/itadori-tran/AppData/Local/Temp/claude/s/019079378335/scratchpad/ng_'+t+'.png')"

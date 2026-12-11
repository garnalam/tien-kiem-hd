# up_bd.sh <url file> <ten> <he/thu_muc>... : tai bd/<ten>_<huong>.png len PixelLab, ghi ref vao bd/upload.txt
. "$1"; ten=$2; shift 2
for t in "$@"; do for h in west south north; do
  f=gen_ai/ket_qua/$t/bd/${ten}_$h.png; [ -f "$f" ] || continue
  r=$(curl -sS -F "file=@$f" "$U" | ~/anaconda3/python.exe -I -c "import json,sys;print(json.load(sys.stdin)['ref'])")
  echo "${ten}_$h $r" >> gen_ai/ket_qua/$t/bd/upload.txt; echo "$t $h $r"
done; done

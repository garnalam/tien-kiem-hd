# tai.sh ten id ... : tai hinh PixelLab, cho toi khi la PNG
A=gen_ai/ban_do/kim/pho_ren_kiem/ai
while [ $# -gt 1 ]; do
  for i in $(seq 1 25); do curl -s -L -o $A/$1.png "https://api.pixellab.ai/mcp/objects/$2/download"; head -c 4 $A/$1.png | grep -q PNG && break; sleep 5; done
  head -c 4 $A/$1.png | grep -q PNG || echo "chua co $1"; shift 2
done

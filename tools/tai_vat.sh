# tai_vat.sh <thu muc> <ten>=<id> ...   (id anh co tien to i: vd vo=i:xxxx) -> <thu muc>/<ten>.png ; cho toi khi ve xong
A=$1; shift; mkdir -p "$A"
lay() { t=${1%%=*}; d=${1#*=}; case $d in i:*) u=https://api.pixellab.ai/mcp/images/${d#i:}/download;; *) u=https://api.pixellab.ai/mcp/objects/$d/download;; esac
  for k in $(seq 40); do curl -sfL -o "$A/$t.png" "$u" && { echo "ok $t"; return; }; sleep 8; done; echo "LOI $t"; }
for e in "$@"; do lay "$e" & done; wait

#!/bin/sh
# Tải ZIP cả nhóm (Idle + Khong_vu_khi + mọi động tác) của 9 nhân vật mới về <hệ>/<thư mục>/dl.  sh tools/tai_nv9.sh [tên...]
DS="kim/nu_giao:1713770b-0f5b-470a-88f2-daad9ea364e2 kim/nam_kiem:4aa9f4c8-c0dd-44bb-a806-06ff792cf975 moc/nu_cung:9d9af13b-1cf7-4bcd-aaf9-92eabe4067cf moc/nam_gay:7a0b56d9-840a-4ddd-be0c-f02a611267cd thuy/nu_truong:d5b34a74-7cc6-497b-88fe-552924d16be2 thuy/nam_quat:e07582b2-b9e5-405f-bb5f-711ebed381e0 hoa/nu_dai_dao:6400e0a1-2b5b-47df-835f-bbbcf3a71722 hoa/nam_tieu4:fbdbcb9c-f00c-41d4-8af9-104476b33fe3 tho/nu_riu:ef383b3e-c1fd-4b30-b012-319ebd5bf21b"
for m in $DS; do
  t=${m%%:*}; id=${m##*:}
  if [ $# -gt 0 ]; then case " $* " in *" $t "*) ;; *) continue;; esac; fi
  d=gen_ai/ket_qua/$t; mkdir -p $d
  curl -sS -f -L -H "Authorization: Bearer $PIXELLAB_SECRET" -o $d/dl.zip "https://api.pixellab.ai/mcp/characters/$id/download" || { echo "LOI $t"; continue; }
  rm -rf $d/dl.tmp; mkdir $d/dl.tmp; (cd $d/dl.tmp && unzip -q ../dl.zip)
  # giữ thư mục Ghep (vũ khí gắn) nếu đã có
  [ -d $d/dl/Ghep ] && mv $d/dl/Ghep $d/dl.tmp/Ghep
  rm -rf $d/dl; mv $d/dl.tmp $d/dl; echo "$t: $(ls $d/dl | tr '\n' ' ')"
done

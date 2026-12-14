# ve phi/dung (ban khong vu khi) + gan vu khi + dua vao game: bash tools/_ngua_ai.sh <ten>
export PYTHONIOENCODING=utf8; T=$1
~/anaconda3/python.exe -I -u tools/cuoi_ngua_lai.py $T ai > gen_ai/cuoi_ngua/moi/$T/ai.log 2>&1
~/anaconda3/python.exe -I -u tools/cuoi_ngua_lai.py $T game >> gen_ai/cuoi_ngua/moi/$T/ai.log 2>&1
grep -v "^  cho" gen_ai/cuoi_ngua/moi/$T/ai.log | grep -i "loi\|phi .*nhun\|Trace\|Error" | cut -c1-200
~/anaconda3/python.exe -I tools/gif_ngua.py $T gen_ai/cuoi_ngua/moi/$T/duyet.gif

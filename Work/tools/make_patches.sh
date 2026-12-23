#!/bin/zsh
# make_patches.sh "FOLDER WITH THE ENGLISH BUILD" VERSION
# writes Patches/VERSION/ (everything) and "Patches/VERSION small/" (credits movies left in Japanese), and proves each patch
set -e
export PATH=/opt/homebrew/bin:$PATH
cd "${0:A:h}/../.."; S="$1"; V="$2"; T=$(mktemp -d); trap 'rm -rf $T' EXIT
O=("" ""); O[1]=$(ls Dancing*1\)/*/*Track\ 1\).bin); O[2]=$(ls Dancing*2\)/*/*Track\ 1\).bin)
want=(0205ef86f46ab9c7b35071c5b9f254e2 a17bd1fd9075077682f84cef181a6f41)
mkdir -p "Patches/$V" "Patches/$V small"
one() { # original english patch     (-A= keeps this Mac's file names out of the patch)
  local out=$T/$RANDOM$RANDOM.${3:t}
  xdelta3 -e -9 -S djw -B 134217728 -A= -f -s "$1" "$2" "$3" &&
  xdelta3 -d -f -s "$1" "$3" $out && cmp $out "$2" &&
  echo "ok  $3  $(stat -f %z "$3") bytes  result md5 $(md5 -q $out)" || { echo "FAILED $3"; return 1 }
  rm -f $out
}
for d in 1 2; do [[ $(md5 -q "$O[$d]") = $want[$d] ]] || { echo "original disc $d is not as expected"; exit 1 }; done
P=()
for d in 1 2; do
  o="$O[$d]"; e="$S/DSV$d-T1.bin"; cp -c "$e" $T/s$d.bin; chmod u+w $T/s$d.bin
  python3 handoff/tools/iso.py "$o" | grep -E '^END[A-Z]*\.STR ' | while read n s z x; do
    dd if="$o" of=$T/s$d.bin bs=2352 skip=$s seek=$s count=$((z/2048)) conv=notrunc 2>/dev/null; done
  one "$o" "$e" "Patches/$V/DSV-English-$V-disc$d.xdelta" & P+=($!)
  one "$o" $T/s$d.bin "Patches/$V small/DSV-English-$V-small-disc$d.xdelta" & P+=($!)
done
for p in $P; do wait $p; done
[[ "$(md5 -q "$O[1]") $(md5 -q "$O[2]")" = "$want" ]] && echo originals unchanged

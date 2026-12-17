for q in "Bethlehem" "Bethlehem from" "Frank Mountain" "Herodium" "Jericho" "Wailing Wall" "Caesarea" "Masada" "Shepherds field" "Jordan River" "Grotto of the Nativity" "Jerusalem temple area" "Dead Sea" "Samaria" "Bethlehem women" "Bethlehem shepherd" "manger" "Hebron road" "Alexandria" "Jerusalem from Mount of Olives"; do
 f="dl/q_$(echo $q|tr ' ' _).txt"; [ -s "$f" ] && continue
 for a in 1 2 3 4; do python3 locsearch.py "$q" > "$f" 2>/dev/null && [ -s "$f" ] && break; sleep 15; done
 sleep 4
done; echo DONE

text = "The quick brown fox jumps over the lazy dog. The dog sleeps, and the fox runs."
clean = text.lower()
for p in ",.!?;:":
    clean = clean.replace(p,"")

words = clean.split()
count = {}
for w in words:
    count[w] = count.get(w,0)+1
top5 = sorted(count.items(),key=lambda kv:kv[1],reverse=True)[:5]

for w,c in top5:
    print(f"{w}: {c}")

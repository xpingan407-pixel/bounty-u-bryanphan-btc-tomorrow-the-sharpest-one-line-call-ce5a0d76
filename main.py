import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
sentence = "BTC closes at $93,400 tomorrow as spot ETF inflows outrun the post-halving miner sell-off for a third straight day."
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as file:
    file.write(sentence + "\n")
print(len(sentence))
# one call, one catalyst, no hedging.

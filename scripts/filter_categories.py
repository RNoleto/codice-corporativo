import re

with open(r"C:\Users\ramon\.gemini\antigravity-cli\brain\501acd3c-757d-400b-810d-58fd3e4cbb9b\.system_generated\steps\707\output.txt", "r", encoding="utf-8") as f:
    text = f.read()

cats = re.findall(r'(/sound-effects/categories/[^\s\n]+)', text)
keywords = ["office", "paper", "camera", "clock", "typewriter", "whoosh", "glitch", "gavel", "heart", "sub-bass", "riser", "boom", "hit", "shutter"]

matched = []
for c in set(cats):
    if any(k in c for k in keywords):
        matched.append(c)

for m in sorted(matched):
    print("https://www.epidemicsound.com" + m)

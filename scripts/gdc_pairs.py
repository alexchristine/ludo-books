"""In cặp đoạn gốc/dịch để soát: các đoạn có tỉ lệ độ dài lệch nhất và các đoạn chỉ định. Dùng: gdc_pairs.py NN [số đoạn lệch] [n1,n2,...]"""
import re, sys
n = int(sys.argv[1]); k = int(sys.argv[2]) if len(sys.argv) > 2 else 8
extra = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else []
P = lambda t: {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^(?:- |#+ )?\[(\d+)\] ?(.*?)(?=\n\n|\Z)', t, re.M | re.S)}
E = P(open(f'level-{n:02d}.en.md', encoding="utf-8").read()); V = P(open(f'level-{n:02d}.vi.md', encoding="utf-8").read())
r = sorted((len(V[i]) / max(1, len(E[i])), i) for i in E if len(E[i]) > 120)
pick = sorted(set([i for _, i in r[:k]] + extra))
for i in pick: print(f'[{i}] ({len(V[i])/len(E[i]):.2f})\nEN: {E[i]}\nVI: {V[i]}\n')

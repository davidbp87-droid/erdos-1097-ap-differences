#!/usr/bin/env python3
"""Independent stdlib verifier for Erdős #1097 witnesses.

P(A) is computed by direct enumeration of triples a, a+d, a+2d
(a different method from the midpoint-pair scoring used in search.py).
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED = {17:32,18:36,19:39,20:42,21:46,22:50,23:53,24:57,25:60,26:64,27:68,28:72,29:76,30:79}
def P(A):
    S=set(A); out=set()
    for a in A:
        for b in A:
            d=b-a
            if d>0 and a+2*d in S:
                out.add(d)
    return out
def main():
    data=json.loads((ROOT/'data'/'witnesses.json').read_text())
    ok=True
    for ns,A in sorted(data.items(),key=lambda kv:int(kv[0])):
        n=int(ns); p=P(A)
        good=(len(A)==n and len(set(A))==n and len(p)==EXPECTED[n])
        ok&=good
        print(f"n={n} |A|={len(A)} |P(A)|={len(p)} expected={EXPECTED[n]} {'OK' if good else 'FAIL'}")
        print(f"  P(A)={sorted(p)}")
    # negative / positive controls
    controls=[
        ("interval 0..16 (P=1..8)", list(range(17)), 8),
        ("known extremal n=16 set from Dec 2026 submission", [0,6,43,46,70,80,86,90,91,92,94,97,102,114,134,182], 28),
        ("witness17 with last point moved 199->200", [11,53,75,79,83,95,96,97,105,111,113,115,126,139,147,155,200], None),
    ]
    for name,A,exp in controls:
        v=len(P(A)); print(f"control: {name}: |P|={v}" + (f" expected={exp}" if exp else " (must be <32)"))
        ok&= (v==exp) if exp else (v<32)
    print("ALL OK" if ok else "FAILURES")
    return 0 if ok else 1
if __name__=='__main__':
    sys.exit(main())

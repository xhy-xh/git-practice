#!/usr/bin/env python3
"""统计 DNA 序列中每种碱基的个数。"""


def base_counts(seq: str) -> dict:
    seq = seq.strip().upper()
    return {base: seq.count(base) for base in "ATGC"}


if __name__ == "__main__":
    sample = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
    counts = base_counts(sample)
    print(f"序列: {sample}")
    for base, n in counts.items():
        print(f"{base}: {n}")

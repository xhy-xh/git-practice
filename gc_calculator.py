#!/usr/bin/env python3
"""计算 DNA 序列的 GC 含量。"""


def gc_content(seq: str) -> float:
    seq = seq.strip().upper()
    if not seq:
        raise ValueError("序列为空")
    gc = seq.count("G") + seq.count("C")
    return gc / len(seq) * 100


def at_content(seq: str) -> float:
    seq = seq.strip().upper()
    if not seq:
        raise ValueError("序列为空")
    at = seq.count("A") + seq.count("T")
    return at / len(seq) * 100


if __name__ == "__main__":
    sample = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
    print(f"序列: {sample}")
    print(f"长度: {len(sample)} bp")
    print(f"GC 含量: {gc_content(sample):.1f}%")
    print(f"AT 含量: {at_content(sample):.1f}%")

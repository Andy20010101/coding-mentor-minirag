
from __future__ import annotations

import argparse
import math
import os
import re
from dataclasses import dataclass
from typing import Dict, List, Tuple

WORD_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> List[str]:
    return WORD_RE.findall(text.lower())


def cosine_sim(a: Dict[str, float], b: Dict[str, float]) -> float:
    if not a or not b:
        return 0.0
    dot = 0.0
    for k, av in a.items():
        bv = b.get(k)
        if bv is not None:
            dot += av * bv
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


@dataclass(frozen=True)
class Doc:
    doc_id: str   # filename
    text: str


def load_corpus(corpus_dir: str) -> List[Doc]:
    docs: List[Doc] = []
    for name in sorted(os.listdir(corpus_dir)):
        if not name.lower().endswith(".txt"):
            continue
        path = os.path.join(corpus_dir, name)
        with open(path, "r", encoding="utf-8") as f:
            docs.append(Doc(doc_id=name, text=f.read()))
    return docs


def build_tfidf(docs: List[Doc]) -> Tuple[Dict[str, float], Dict[str, Dict[str, float]]]:
    tokenized: Dict[str, List[str]] = {}
    df: Dict[str, int] = {}

    for d in docs:
        toks = tokenize(d.text)
        tokenized[d.doc_id] = toks
        seen = set(toks)
        for t in seen:
            df[t] = df.get(t, 0) + 1

    n_docs = max(len(docs), 1)
    idf: Dict[str, float] = {}
    for t, c in df.items():
        idf[t] = math.log((n_docs + 1) / (c + 1)) + 1.0

    doc_vecs: Dict[str, Dict[str, float]] = {}
    for doc_id, toks in tokenized.items():
        tf: Dict[str, int] = {}
        for t in toks:
            tf[t] = tf.get(t, 0) + 1
        vec: Dict[str, float] = {}
        for t, c in tf.items():
            vec[t] = (1.0 + math.log(c)) * idf.get(t, 0.0)
        doc_vecs[doc_id] = vec

    return idf, doc_vecs


def vectorize_query(query: str, idf: Dict[str, float]) -> Dict[str, float]:
    toks = tokenize(query)
    tf: Dict[str, int] = {}
    for t in toks:
        tf[t] = tf.get(t, 0) + 1

    vec: Dict[str, float] = {}
    for t, c in tf.items():
        if t in idf:
            vec[t] = (1.0 + math.log(c)) * idf[t]
    return vec


def search(query: str, docs: List[Doc], topk: int = 3) -> List[Tuple[str, float]]:
    idf, doc_vecs = build_tfidf(docs)
    qv = vectorize_query(query, idf)
    scored = [(doc_id, cosine_sim(qv, dv)) for doc_id, dv in doc_vecs.items()]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[: max(topk, 1)]

def find_snippet(query: str, text: str, max_len: int = 180) -> str:
    """
    Return one line from text that matches any query token (case-insensitive).
    """
    q_tokens = tokenize(query)
    if not q_tokens:
        return ""

    for line in text.splitlines():
        ll = line.strip()
        if not ll:
            continue
        low = ll.lower()
        if any(t in low for t in q_tokens):
            return (ll[: max_len - 1] + "…") if len(ll) > max_len else ll

    return ""

def main() -> int:
    ap = argparse.ArgumentParser(description="Mini-RAG: TF-IDF search over .txt files")
    ap.add_argument("--corpus", required=True, help="Directory containing .txt files")
    ap.add_argument("--query", required=True, help="Search query")
    ap.add_argument("--topk", type=int, default=3, help="Top K results")
    ap.add_argument("--show-snippet", action="store_true", help="Show a matching line for the top result")
    args = ap.parse_args()

    docs = load_corpus(args.corpus)
    if not docs:
        print("No .txt files found in corpus directory.")
        return 2

    idf, _ = build_tfidf(docs)
    qv = vectorize_query(args.query, idf)
    if not qv:
        print("Query terms not found in corpus (no overlap).")
        return 2
    results = search(args.query, docs, topk=args.topk)
    for rank, (doc_id, score) in enumerate(results, start=1):
        print(f"{rank}. {doc_id}\t{score:.4f}")
        if args.show_snippet and rank == 1:
            doc_map = {d.doc_id: d for d in docs}
            snip = find_snippet(args.query, doc_map[doc_id].text)
            if snip:
                print(f"   > {snip}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
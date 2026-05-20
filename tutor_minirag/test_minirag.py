from pathlib import Path

from minirag import load_corpus, search, find_snippet

from minirag import load_corpus, search

from minirag import load_corpus

def test_load_empty_dir(tmp_path):
    docs = load_corpus(str(tmp_path))
    assert docs == []

    
def _docs():
    corpus = Path(__file__).parent / "sample_corpus"
    return load_corpus(str(corpus))


def test_query_python():
    top1 = search("list comprehension", _docs(), topk=1)[0][0]
    assert top1 == "python.txt"


def test_query_docker():
    top1 = search("containers reproducibility", _docs(), topk=1)[0][0]
    assert top1 == "docker.txt"


def test_query_rehab():
    top1 = search("calf pain walking", _docs(), topk=1)[0][0]
    assert top1 == "rehab.txt"


def test_find_snippet_python():
    docs = _docs()
    py = next(d for d in docs if d.doc_id == "python.txt")
    snip = find_snippet("list comprehension", py.text)
    assert "list comprehension" in snip.lower()
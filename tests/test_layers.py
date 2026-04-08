from mempalace.layers import Layer3


class _StubCollection:
    def __init__(self, results):
        self.results = results

    def query(self, **kwargs):
        return self.results


class _StubClient:
    def __init__(self, collection):
        self.collection = collection

    def get_collection(self, name):
        return self.collection


def test_search_handles_empty_query_payload(monkeypatch):
    collection = _StubCollection({"documents": [], "metadatas": [], "distances": []})
    monkeypatch.setattr(
        "mempalace.layers.chromadb.PersistentClient",
        lambda path: _StubClient(collection),
    )

    layer = Layer3("/tmp/palace")
    assert layer.search("anything") == "No results found."


def test_search_raw_handles_empty_query_payload(monkeypatch):
    collection = _StubCollection({"documents": [], "metadatas": [], "distances": []})
    monkeypatch.setattr(
        "mempalace.layers.chromadb.PersistentClient",
        lambda path: _StubClient(collection),
    )

    layer = Layer3("/tmp/palace")
    assert layer.search_raw("anything") == []

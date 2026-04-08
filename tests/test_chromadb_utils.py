from mempalace.chromadb_utils import get_all


def test_get_all_batches_across_pages(seeded_collection):
    results = get_all(
        seeded_collection,
        include=["documents", "metadatas"],
        batch_size=2,
    )

    assert len(results["ids"]) == 4
    assert len(results["documents"]) == 4
    assert len(results["metadatas"]) == 4

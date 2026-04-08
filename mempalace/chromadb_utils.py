"""Shared ChromaDB helpers for batched collection reads."""

from __future__ import annotations

from typing import Iterator


DEFAULT_BATCH_SIZE = 500


def _batch_len(batch: dict) -> int:
    """Return the number of rows in a ChromaDB ``get`` response."""
    for key in ("ids", "documents", "metadatas", "embeddings"):
        values = batch.get(key)
        if values:
            return len(values)
    return 0


def iter_get(
    collection,
    *,
    include: list | None = None,
    where: dict | None = None,
    batch_size: int = DEFAULT_BATCH_SIZE,
) -> Iterator[dict]:
    """Yield ``collection.get`` batches until the collection is exhausted."""
    offset = 0
    while True:
        kwargs = {"limit": batch_size, "offset": offset}
        if include:
            kwargs["include"] = include
        if where:
            kwargs["where"] = where

        batch = collection.get(**kwargs)
        size = _batch_len(batch)
        if size == 0:
            break

        yield batch

        if size < batch_size:
            break
        offset += size


def get_all(
    collection,
    *,
    include: list | None = None,
    where: dict | None = None,
    batch_size: int = DEFAULT_BATCH_SIZE,
) -> dict:
    """Collect every record from a collection using batched ``get`` calls."""
    keys = {"ids"}
    if include:
        keys.update(include)

    results = {key: [] for key in keys}
    for batch in iter_get(collection, include=include, where=where, batch_size=batch_size):
        for key in keys:
            values = batch.get(key)
            if values is None:
                continue
            results[key].extend(values)
    return results

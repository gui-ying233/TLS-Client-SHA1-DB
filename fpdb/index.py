"""Generate compact client-family indexes from observed TLS fingerprint tuples."""
from __future__ import annotations

from pathlib import Path
from collections.abc import Mapping
from typing import cast

from fpdb.core import FIELDS, ROOT, DataError, canonical, columns, digest, read_json
from fpdb.evidence import validate_evidence
from fpdb.schema import Record


def shard_path(root: Path, field: str, sha1: str) -> Path:
    # The on-disk names keep '+' and '=' and replace only '/'.
    return root / "data" / "index" / field / (sha1.replace("/", "_") + ".json")


def observation_rows(record: Record) -> list[Mapping[str, object]]:
    """Keep joint evidence and any legacy summary tuple it does not cover."""
    rows: list[Mapping[str, object]] = list(record.get("evidence", []))
    for summary in record["observations"]:
        if not any(all(row.get(key) == value for key, value in summary.items())
                   for row in rows):
            rows.append(summary)
    return rows


def compact_entry(language: str, client: str, row: Mapping[str, object],
                  field: str) -> dict[str, str]:
    return {"language": language, "client": client,
            **{name: cast(str, row[name]) for name in FIELDS if name != field and name in row}}


def build(root: Path = ROOT) -> bool:
    directory = root / "data" / "index"
    buckets: dict[Path, dict[str, dict[str, str]]] = {}
    for source in sorted((root / "data" / "observations").rglob("*.json")):
        record = cast(Record, read_json(source))
        identity = record["identity"]
        if record.get("schema_version") != 1 or record.get("record_id") != digest(identity):
            raise DataError(f"Invalid observation record: {source}")
        columns(record["observations"])
        if "evidence" in record:
            validate_evidence(record["evidence"])
        for row in observation_rows(record):
            for field in FIELDS:
                if field not in row:
                    continue
                path = shard_path(root, field, cast(str, row[field]))
                entry = compact_entry(identity["language"], identity["client"], row, field)
                buckets.setdefault(path, {})[canonical(entry)] = entry

    changed = False
    for path in sorted(buckets):
        entries = [item for _, item in sorted(buckets[path].items())]
        content = canonical(entries) + "\n"
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(".tmp")
        temporary.write_text(content, encoding="utf-8", newline="\n")
        temporary.replace(path)
        changed = True

    for path in directory.rglob("*.json") if directory.exists() else ():
        if path not in buckets:
            path.unlink()
            changed = True
    if directory.exists():
        for field in FIELDS:
            folder = directory / field
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()

    legacy = root / "data" / "index.json"
    if legacy.exists():
        legacy.unlink()
        changed = True
    return changed


if __name__ == "__main__":
    print("index_changed=" + str(build()).lower())

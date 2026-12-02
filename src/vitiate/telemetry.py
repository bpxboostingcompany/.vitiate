from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class TelemetryRecord:
    source: str
    match_id: str
    payload: dict


class ParquetDatasetRegistry:
    """Records approved dataset locations without adding a database dependency."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def list_datasets(self) -> tuple[Path, ...]:
        return tuple(sorted(path for path in self.root.rglob("*.parquet") if path.is_file()))

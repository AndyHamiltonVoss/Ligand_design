from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

import numpy as np
import pandas as pd


@dataclass
class LigandLibrary:
    smiles: Sequence[str]
    ids: Sequence[str]

    @classmethod
    def from_dataframe(cls, df: pd.DataFrame, smiles_column: str = "smiles", id_column: str = "id") -> "LigandLibrary":
        return cls(smiles=df[smiles_column].tolist(), ids=df[id_column].tolist())

    def sample(self, n: int, random_state: int | None = None) -> "LigandLibrary":
        rng = np.random.default_rng(random_state)
        indices = rng.choice(len(self.smiles), size=min(n, len(self.smiles)), replace=False)
        return LigandLibrary([self.smiles[i] for i in indices], [self.ids[i] for i in indices])


@dataclass
class ProteinTarget:
    name: str
    sequence: str
    fasta: str | None = None
    metadata: dict | None = None

    def __post_init__(self) -> None:
        if self.metadata is None:
            self.metadata = {}

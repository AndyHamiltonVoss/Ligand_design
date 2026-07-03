from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass
class Boltz2OpenFEEnvironment:
    target_name: str
    ligand_library: Sequence[str]
    max_steps: int = 100
    batch_size: int = 8

    def reset(self) -> dict:
        self._step = 0
        self._selected: list[str] = []
        return {"step": self._step, "selected": self._selected}

    def step(self, ligand_indices: Sequence[int]) -> dict:
        self._step += 1
        selected_smiles = [self.ligand_library[i] for i in ligand_indices]
        self._selected.extend(selected_smiles)
        rewards = [self._simulate_reward(smiles) for smiles in selected_smiles]
        done = self._step >= self.max_steps
        return {
            "step": self._step,
            "selected": selected_smiles,
            "rewards": rewards,
            "done": done,
        }

    def _simulate_reward(self, smiles: str) -> float:
        # Placeholder: Boltz-2 + OpenFE ABFE pipeline should compute the true binding free energy.
        return float(-np.log1p(abs(hash(smiles)) % 100) - np.random.default_rng(abs(hash(smiles)) % 2).normal())

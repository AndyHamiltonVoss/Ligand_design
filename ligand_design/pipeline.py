from __future__ import annotations

from typing import Sequence

from .agent import ReinforcementLearner
from .environment import Boltz2OpenFEEnvironment
from .data import LigandLibrary, ProteinTarget


class LigandDesignPipeline:
    def __init__(
        self,
        target: ProteinTarget,
        ligand_library: LigandLibrary,
        max_steps: int = 25,
        batch_size: int = 8,
    ) -> None:
        self.target = target
        self.ligand_library = ligand_library
        self.environment = Boltz2OpenFEEnvironment(
            target_name=target.name,
            ligand_library=ligand_library.smiles,
            max_steps=max_steps,
            batch_size=batch_size,
        )
        self.agent = ReinforcementLearner(action_size=len(ligand_library.smiles), exploration_rate=0.15)

    def run(self) -> dict:
        state = self.environment.reset()
        available_indices = list(range(len(self.ligand_library.smiles)))
        selected_results = []

        while True:
            batch_indices = self.agent.select_actions(available_indices, self.environment.batch_size)
            if not batch_indices:
                break

            step_result = self.environment.step(batch_indices)
            selected_results.extend(
                {
                    "smiles": self.ligand_library.smiles[i],
                    "id": self.ligand_library.ids[i],
                    "reward": reward,
                }
                for i, reward in zip(batch_indices, step_result["rewards"])
            )

            self.agent.update(batch_indices, step_result["rewards"])
            available_indices = [idx for idx in available_indices if idx not in batch_indices]

            if step_result["done"]:
                break

        return {
            "target": self.target.name,
            "selection_count": len(selected_results),
            "results": selected_results,
        }

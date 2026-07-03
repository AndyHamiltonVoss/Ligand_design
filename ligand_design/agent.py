from __future__ import annotations

from typing import Sequence

import numpy as np


class ReinforcementLearner:
    def __init__(self, action_size: int, exploration_rate: float = 0.2) -> None:
        self.action_size = action_size
        self.exploration_rate = exploration_rate
        self.q_values = np.zeros(action_size, dtype=float)

    def select_actions(self, available_indices: Sequence[int], batch_size: int) -> list[int]:
        if np.random.random() < self.exploration_rate:
            return list(np.random.choice(available_indices, size=min(batch_size, len(available_indices)), replace=False))

        values = [(idx, self.q_values[idx]) for idx in available_indices]
        values.sort(key=lambda item: item[1], reverse=True)
        return [idx for idx, _ in values[:batch_size]]

    def update(self, indices: Sequence[int], rewards: Sequence[float], learning_rate: float = 0.1) -> None:
        for idx, reward in zip(indices, rewards):
            self.q_values[idx] += learning_rate * (reward - self.q_values[idx])

# Ligand_design

A reinforcement learning platform for identifying high-affinity ligands from large chemical libraries with Boltz-2 and OpenFE ABFE.

## Objective

This project is a prototype framework for efficient ligand discovery. It uses a reinforcement learning agent to prioritize compounds for evaluation, instead of exhaustively scoring every molecule in the library.

The workflow is:
1. The agent selects candidate ligands from a chemical library.
2. Boltz-2 predicts protein–ligand complex structures for the selected compounds.
3. OpenFE absolute binding free energy (ABFE) calculations estimate binding affinity.
4. The reward signal is derived from the ABFE estimate and is used to update the agent.
5. The agent iteratively refines ligand selection to maximize the discovery of potent binders while minimizing expensive simulations.

## Project Structure

- `ligand_design/data.py`: ligand library and protein target data models.
- `ligand_design/environment.py`: environment stub for Boltz-2 + OpenFE evaluation and reward generation.
- `ligand_design/agent.py`: reinforcement learning agent for selecting ligands.
- `ligand_design/pipeline.py`: end-to-end ligand selection pipeline.
- `examples/run_pipeline.py`: example runner for the prototype workflow.

## Installation

```bash
python -m pip install -e .
```

## Usage

```bash
python examples/run_pipeline.py
```

## Notes

The current scaffold uses placeholder reward logic in `ligand_design/environment.py`.
To enable real ligand design, implement Boltz-2 inference and OpenFE ABFE calls in the environment step function.

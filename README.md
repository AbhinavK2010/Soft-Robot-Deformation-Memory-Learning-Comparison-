# Soft-Robot-Deformation-Memory-Learning-Comparison-
My project investigates whether deformation-based memory improves soft-robot locomotion compared with standard PPO and action memory. Using EvoGym, I compare all three approaches and test their robustness to observation noise.

# Deformation Memory in Soft Robot Locomotion

## Overview

This project investigates whether memory of successful body deformations can improve soft-robot locomotion compared with conventional reinforcement learning and action-based memory.

Using the EvoGym physics simulator, the project evaluates three approaches to controlling a soft robot in the `BridgeWalker-v0` environment:

1. **Baseline PPO:** Standard Proximal Policy Optimization (PPO), without an additional memory mechanism.
2. **Action Memory:** Stores successful state-action experiences and retrieves actions associated with similar states.
3. **Deformation Memory:** Stores successful actions associated with body-deformation states and retrieves actions when similar deformations occur again.

The central research question is:

> Does storing and retrieving successful body-deformation experiences improve soft-robot locomotion compared with standard PPO and action memory?

## Research Objectives

- Evaluate whether deformation-based memory improves locomotion performance.
- Compare deformation memory against conventional PPO and action memory.
- Investigate whether memory-based control affects learning efficiency and convergence.
- Examine the robustness of each approach under noisy observations.

## Methodology

### Simulation Environment

Experiments are conducted using EvoGym, a physics-based simulator designed for soft-robot locomotion.

- Environment: `BridgeWalker-v0`
- Robot morphology: Fixed across all experimental conditions
- Reinforcement learning algorithm: Proximal Policy Optimization (PPO)
- Framework: Stable-Baselines3

### Memory Mechanisms

Both memory-based approaches use previously successful experiences to influence the robot's actions.

**Action Memory**

Stores successful state-action pairs. When the robot encounters a similar state, the memory system retrieves the corresponding action.

**Deformation Memory**

Stores successful actions associated with the robot's body-deformation state. Deformation is represented using the positions of voxel corners relative to the robot's centre of mass. When a similar deformation is encountered, the system retrieves an associated action.

The retrieved action is blended with the PPO policy's action when a suitable memory match is available.

## Experimental Design

The three approaches are trained under the same general experimental conditions.

| Parameter | Configuration |
|---|---|
| Environment | BridgeWalker-v0 |
| Training timesteps | 800,000 per run |
| Random seeds | 0, 1, 2 |
| Learning algorithm | PPO |
| Learning rate | Linearly annealed from 0.0003 to 0 |

The same random seeds and training budget are used across the three experimental conditions to support a fair comparison.

## Evaluation

Performance is assessed using several metrics:

- **Reward:** Overall performance in the environment.
- **Centre-of-mass displacement:** Measures the robot's locomotion progress.
- **Episode length:** Measures how long the robot operates during an episode.
- **Task completion:** Tracks whether the task is successfully completed.
- **Convergence speed:** Examines how quickly training performance stabilises.
- **Stability:** Evaluates consistency of locomotion.

### Observation-Noise Experiments

An additional experiment investigates robustness to observation noise.

Gaussian noise is introduced at different levels during evaluation to examine how each controller performs when its observations become less reliable.

The three approaches are compared across the same noise levels, allowing their performance degradation to be examined.

## Repository Structure

The repository contains the training and evaluation code, saved PPO models, experimental results, and memory-bank data.

*Exact file and directory descriptions can be added once the repository structure is finalised.*

## Reproducibility

Experiments use fixed random seeds (0, 1, and 2), consistent training budgets, and a shared simulation environment.

Training and evaluation outputs are retained to support comparisons between experimental conditions.

## Research Scope

The current study focuses on a fixed robot morphology in a single EvoGym environment. Its primary objective is to compare the effects of different memory mechanisms on locomotion and their behaviour under observation noise.

## Acknowledgements

This project uses EvoGym for soft-robot simulation and Stable-Baselines3 for reinforcement learning.

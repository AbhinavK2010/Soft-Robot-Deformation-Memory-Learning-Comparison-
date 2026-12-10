# Experimental Results

## 1. Experimental Setup

Three reinforcement-learning approaches were evaluated in the EvoGym `BridgeWalker-v0` environment:

- **Baseline PPO:** Standard Proximal Policy Optimization without an additional memory mechanism.
- **Action Memory:** Retrieves actions associated with previously successful, similar states.
- **Deformation Memory:** Retrieves actions associated with previously successful, similar body-deformation states.

Each approach was trained for approximately 800,000 timesteps using random seeds 0, 1, and 2.

## 2. Observation-Noise Experiment

An additional experiment examined how the three approaches performed under different levels of Gaussian observation noise.

The following results are from seed 0 only. Rewards represent mean stochastic evaluation rewards.

| Noise level | Baseline PPO | Action Memory | Deformation Memory |
|---:|---:|---:|---:|
| 0.0 | 3.875 | 3.193 | 2.522 |
| 0.1 | 3.842 | 3.441 | 2.178 |
| 0.2 | 3.966 | 3.235 | 2.266 |
| 0.5 | 3.996 | 3.629 | 2.583 |
| 1.0 | 4.067 | 3.454 | 2.110 |
| 2.0 | 3.556 | 3.538 | 2.542 |

### Preliminary Observations

- Baseline PPO achieved the highest reward at every tested noise level.
- Action Memory consistently outperformed Deformation Memory in this seed.
- Performance did not decrease monotonically as noise increased.
- Deformation Memory did not demonstrate an improvement over the baseline in this experiment.

These findings are preliminary and should not be generalised beyond the tested seed.

## 3. Interpretation and Limitations

The initial results do not support the hypothesis that deformation-based memory necessarily improves locomotion performance.

Further analysis across all three random seeds is needed to determine whether these patterns are consistent.

The study is limited to one robot morphology and one simulation environment. The observation-noise experiment also requires evaluation across additional seeds before stronger conclusions can be drawn.

## 4. Reproducibility

The experiments use fixed random seeds, a consistent training budget, and the same simulation environment across the three experimental conditions.

Additional evaluation data and experimental outputs are maintained in the repository.

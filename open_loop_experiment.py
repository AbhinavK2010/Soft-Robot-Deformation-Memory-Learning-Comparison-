import gymnasium as gym
import evogym.envs
import numpy as np
import time

# 0 = Empty, 1 = Rigid, 2 = Soft, 3 = Horizontal Actuator (Orange), 4 = Vertical Actuator (Blue)
# Exact replication of the curved overarching morphology from the image:
exact_body = np.array([
    [0, 3, 3, 3, 0],  # Row 0: Top arch ceiling
    [3, 3, 0, 3, 3],  # Row 1: Upper shoulders split by the inner arch clearance
    [3, 0, 0, 0, 3],  # Row 2: Mid-leg segments
    [3, 0, 0, 0, 3],  # Row 3: Lower-leg segments
    [3, 0, 0, 0, 4]   # Row 4: Orange left base foot vs Blue right base foot block
])

class OpenLoopMemoryExperiment:
    def __init__(self):
        pass

    def run_trial(self, num_steps=500):
        env = gym.make('Walker-v0', body=exact_body, render_mode='human')
        obs, info = env.reset()
        
        action_space_size = env.action_space.shape[0]
        freq = 0.25 
        
        print(f"\n=== Running Exact Muscle Match (Actuators: {action_space_size}) ===")
        
        for step in range(num_steps):
            action = np.zeros(action_space_size)
            raw_signal = np.sin(step * freq)
            
            # Since the robot consists entirely of muscles (orange and blue), EvoGym maps 
            # them in order. We split the control between the orange main body and the blue foot:
            for idx in range(action_space_size):
                if idx == action_space_size - 1:
                    # The lone blue foot block at the bottom right contracts/expands 
                    # out-of-phase to pick itself up and drop back down to break floor stickiness
                    action[idx] = np.sin(step * freq - 1.2) * 1.0
                else:
                    # The orange body acts as a traveling compression wave from left to right
                    # Shift the phase based on index so the body undulates smoothly forward
                    action[idx] = np.sin(step * freq - (idx * 0.4)) * 0.8

            obs, reward, terminated, truncated, info = env.step(action)
            env.render()
            
            if terminated or truncated:
                break
        
        env.close()

experiment = OpenLoopMemoryExperiment()
experiment.run_trial()

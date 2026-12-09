import gym
import evogym.envs
import numpy as np

# 1. Initialize an environment with an obstacle (e.g., 'BridgeWalking-v0' or 'Downhill-v0')
# Adjust the environment name based on which specific obstacle task you are running
env = gym.make('BridgeWalking-v0')
obs = env.reset()

# Get the action space size (number of actuated voxels in your robot)
action_space_size = env.action_space.shape[0]

print(f"Robot initialized with {action_space_size} actuators.")

# Simulation loop
for step in range(500):
    
    # --- MORPHING LOGIC ---
    if step < 100:
        # Phase 1: Normal Locomotion (Standard walking gait)
        # Using a simple sine wave for standard locomotion
        action = np.sin(step * 0.2) * np.ones(action_space_size)
        
    elif 100 <= step < 250:
        # Phase 2: Squeeze/Deform to clear the obstacle
        # Force a shape change: contract some voxels, expand others
        # Here we alternate actuators to flatten the profile (reduce width/height)
        action = np.array([0.6 if i % 2 == 0 else -0.6 for i in range(action_space_size)])
        
    else:
        # Phase 3: Restore original shape and resume locomotion
        action = np.sin(step * 0.2) * np.ones(action_space_size)

    # Step the environment
    obs, reward, done, info = env.step(action)
    
    # Render the simulation so you can watch the shape change
    env.render()

    if done:
        break

env.close()
print("Simulation finished!")
import pybullet as p
import pybullet_data
import time
import math
import numpy as np

class SoftRobotEnv:
    def __init__(self, mode="DEFORMATION"):
        self.mode = mode # "CONTROL" or "DEFORMATION"
        
    def reset(self):
        # Clean setup
        p.connect(p.GUI)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setGravity(0, 0, -9.81)
        
        # Load Ground
        self.plane_id = p.loadURDF("plane.urdf")
        p.changeDynamics(self.plane_id, -1, lateralFriction=2.0)
        
        # Load Wall (Clearance gap adjusted slightly higher to allow room to squeeze)
        wall_visual = p.createVisualShape(p.GEOM_BOX, halfExtents=[0.1, 1.5, 0.5], rgbaColor=[0.7, 0.7, 0.7, 1])
        wall_collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.1, 1.5, 0.5])
        p.createMultiBody(baseMass=0, baseCollisionShapeIndex=wall_collision, baseVisualShapeIndex=wall_visual, basePosition=[0.8, 0, 0.57])
        
        # Load Robot
        self.robot_id = p.loadURDF("worm.urdf", [0, 0, 0.05])
        self.num_joints = p.getNumJoints(self.robot_id)
        for j in range(self.num_joints):
            p.changeDynamics(self.robot_id, j, lateralFriction=2.0)
            
        return self.get_observation()

    def get_observation(self):
        # The agent senses its distance to the wall and its current joint positions
        head_pos, _ = p.getBasePositionAndOrientation(self.robot_id)
        wall_distance = 0.8 - head_pos[0]
        
        joint_states = p.getJointStates(self.robot_id, range(self.num_joints))
        joint_angles = [state[0] for state in joint_states]
        
        # Return state vector
        return np.array([wall_distance] + joint_angles)

    def step(self, actions):
        if self.mode == "DEFORMATION":
            # Actions represent target SHAPES (angles)
            for j in range(self.num_joints):
                target_angle = actions[j]
                p.setJointMotorControl2(self.robot_id, j, p.POSITION_CONTROL, targetPosition=target_angle, force=4.0)
        
        elif self.mode == "CONTROL":
            # Actions represent raw motor FORCES
            for j in range(self.num_joints):
                target_force = actions[j] * 5.0 # Scale force output
                p.setJointMotorControl2(self.robot_id, j, p.TORQUE_CONTROL, force=target_force)
                
        p.stepSimulation()
        
        # Calculate Reward (Forward progress in X direction)
        head_pos, _ = p.getBasePositionAndOrientation(self.robot_id)
        reward = head_pos[0] # The further forward it goes, the higher the reward
        
        # Check if it passed the wall completely
        done = True if head_pos[0] > 1.2 else False
        return self.get_observation(), reward, done

# --- Simple Q-Learning / Policy Gradient Approximation for Testing ---
def train_agent(mode):
    env = SoftRobotEnv(mode=mode)
    obs = env.reset()
    
    print(f"\nStarting Brain Training for {mode} Agent...")
    
    for step in range(500):
        # Simulate neural network choosing an action based on distance to wall
        wall_dist = obs[0]
        
        if wall_dist < 0.2:
            # IT SEES THE WALL! The brain chooses to flatten out
            if mode == "DEFORMATION":
                # Deformation memory chooses flat target shapes (angles close to 0)
                actions = np.zeros(env.num_joints) 
            else:
                # Raw control tries to blast forward with brute force power
                actions = np.ones(env.num_joints) * 0.8
        else:
            # Normal crawling rhythm when far away
            t = step * 0.01
            actions = np.array([0.5 * math.sin(2 * math.pi * 1.0 * t + (j * 0.4)) for j in range(env.num_joints)])
            
        obs, reward, done = env.step(actions)
        time.sleep(0.005)
        
    p.disconnect()

# Run the Deformation Memory Agent first to see it react
train_agent(mode="DEFORMATION")
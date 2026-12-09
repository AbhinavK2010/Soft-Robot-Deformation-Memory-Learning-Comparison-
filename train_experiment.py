import pybullet as p
import pybullet_data
import time
import math
import numpy as np

def setup_simulation():
    p.connect(p.GUI)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.81)
    
    # Floor
    plane_id = p.loadURDF("plane.urdf")
    p.changeDynamics(plane_id, -1, lateralFriction=2.0)
    
    # Create an Obstacle Wall with a low clearance gap
    # Wall Visual Box
    wall_visual = p.createVisualShape(p.GEOM_BOX, halfExtents=[0.1, 1.5, 0.5], rgbaColor=[0.7, 0.7, 0.7, 1])
    wall_collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.1, 1.5, 0.5])
    
    # Place wall slightly off the ground (creating a 0.08m gap)
    p.createMultiBody(baseMass=0,
                      baseCollisionShapeIndex=wall_collision,
                      baseVisualShapeIndex=wall_visual,
                      basePosition=[1.0, 0, 0.58]) # 0.58 height - 0.5 half-extent = 0.08 clearance
                      
    return plane_id

def run_episode(mode="DEFORMATION"):
    """
    mode options: 
    - "CONTROL": Agent directly outputs raw torques
    - "DEFORMATION": Agent outputs target shapes (angles)
    """
    plane_id = setup_simulation()
    robot_id = p.loadURDF("worm.urdf", [0, 0, 0.05])
    num_joints = p.getNumJoints(robot_id)
    
    for j in range(num_joints):
        p.changeDynamics(robot_id, j, lateralFriction=2.0)
        
    print(f"--- Starting Episode in {mode} Mode ---")
    
    # Simulated RL Action steps
    for step in range(1000):
        t = step * 0.01
        
        if mode == "DEFORMATION":
            # The network determines the TARGET SHAPE configuration
            for j in range(num_joints):
                target_angle = 0.5 * math.sin(2 * math.pi * 1.0 * t + (j * 0.4))
                p.setJointMotorControl2(robot_id, j, p.POSITION_CONTROL, targetPosition=target_angle, force=4.0)
                
        elif mode == "CONTROL":
            # The network determines the RAW FORCE/TORQUE commands directly
            for j in range(num_joints):
                raw_torque = 3.5 * math.sin(2 * math.pi * 1.0 * t + (j * 0.4))
                p.setJointMotorControl2(robot_id, j, p.TORQUE_CONTROL, force=raw_torque)
        
        p.stepSimulation()
        
        # Track the robot's current position without moving the camera
        head_pos, _ = p.getBasePositionAndOrientation(robot_id)
        
        if step % 200 == 0:
            print(f"Step {step}: Robot position X = {head_pos[0]:.2f}")
            
        time.sleep(0.005)
        
    p.disconnect()

# --- Run the Demo ---
run_episode(mode="DEFORMATION")
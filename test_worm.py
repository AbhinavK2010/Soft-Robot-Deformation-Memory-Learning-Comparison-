# %%
import pybullet as p
import pybullet_data
import time
import math

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

plane_id = p.loadURDF("plane.urdf")
robot_id = p.loadURDF("worm.urdf", [0, 0, 0.1])

# Apply high friction so it grips realistically
p.changeDynamics(plane_id, -1, lateralFriction=2.0)
num_joints = p.getNumJoints(robot_id)

for joint_idx in range(num_joints):
    p.changeDynamics(robot_id, joint_idx, lateralFriction=2.0)

# Simulation loop
for i in range(1500):
    t = i * 0.01
    
    # Send a phase-shifted wave down the spine of the robot
    for j in range(num_joints):
        # The phase offset (j * 0.5) creates the undulating travel wave
        target_angle = 0.5 * math.sin(2 * math.pi * 1.0 * t - (j * 0.5))
        p.setJointMotorControl2(robot_id, j, p.POSITION_CONTROL, targetPosition=target_angle, force=4.0)
    
    p.stepSimulation()
    time.sleep(0.01)

p.disconnect()
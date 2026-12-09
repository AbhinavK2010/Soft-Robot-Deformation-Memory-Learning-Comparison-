import pybullet as p
import pybullet_data
import time


p.connect(p.GUI)


p.setAdditionalSearchPath(pybullet_data.getDataPath())


p.setGravity(0, 0, -9.8)


plane = p.loadURDF("plane.urdf")

# Load KUKA robot arm
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

# Load a cube object
cube = p.loadURDF(
    "cube_small.urdf",
    basePosition=[0.5, 0, 0.02]
)


num_joints = p.getNumJoints(robot)

# updated joint info real time
print("Robot joints:")
for i in range(num_joints):
    print(i, p.getJointInfo(robot, i)[1].decode("utf-8"))

# End effector link index for KUKA
end_effector_index = 6

# Create sliders (BONUS requirement)
x_slider = p.addUserDebugParameter("Target X", 0.2, 0.8, 0.5)
y_slider = p.addUserDebugParameter("Target Y", -0.5, 0.5, 0)
z_slider = p.addUserDebugParameter("Target Z", 0.1, 0.8, 0.4)

# Simulation loop
while True:
    # Read slider values
    x = p.readUserDebugParameter(x_slider)
    y = p.readUserDebugParameter(y_slider)
    z = p.readUserDebugParameter(z_slider)

    target_position = [x, y, z]

    # Calculate inverse kinematics
    joint_positions = p.calculateInverseKinematics(
        robot,
        end_effector_index,
        target_position
    )

    # Move robot joints
    for joint_index in range(num_joints):
        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint_index,
            controlMode=p.POSITION_CONTROL,
            targetPosition=joint_positions[joint_index]
        )

    # Get and print end effector position
    end_effector_state = p.getLinkState(robot, end_effector_index)
    position = end_effector_state[0]

    print(f"End Effector Position: {position}")

    # Step simulation
    p.stepSimulation()
    time.sleep(1 / 240)
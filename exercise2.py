import pybullet as p
import pybullet_data
import time


p.connect(p.GUI)


p.setAdditionalSearchPath(pybullet_data.getDataPath())


p.setGravity(0, 0, -9.8)


plane = p.loadURDF("plane.urdf")

# online robot (r2d2) model urdf found which is used for this simulations further implementation
robot = p.loadURDF("r2d2.urdf", [0, 0, 0.5])


box_shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.5, 0.5, 0.5])

obstacle1 = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=box_shape,
    basePosition=[3, 0, 0.5]
)

obstacle2 = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=box_shape,
    basePosition=[0, 3, 0.5]
)

# movement function
def move_robot(x_velocity, y_velocity, duration):
    for _ in range(duration):

        p.resetBaseVelocity(
            robot,
            linearVelocity=[x_velocity, y_velocity, 0]
        )

        p.stepSimulation()

        # Odometry
        position, orientation = p.getBasePositionAndOrientation(robot)

        print("Position:", position)
        print("Orientation:", orientation)

        time.sleep(1 / 240)


# Move forward
print("Moving forward")
move_robot(2, 0, 500)

# Move backward
print("Moving backward")
move_robot(-2, 0, 500)

# Turn (sideways movement)
print("Turning")
move_robot(0, 2, 500)

p.disconnect()
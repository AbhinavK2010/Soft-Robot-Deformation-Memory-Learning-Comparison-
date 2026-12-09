import pybullet as p
import pybullet_data
import time

physicsClient = p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -9.8)

#create the objects
plane_id = p.loadURDF("plane.urdf")
cube_id = p.loadURDF("cube_small.urdf", [0, 0, 1])


for i in range(500):


    if i == 100:
        p.applyExternalForce(
            cube_id,
            -1,
            forceObj=[20, 0, 0],
            posObj=[0, 0, 0],
            flags=p.WORLD_FRAME
        )

    p.stepSimulation()

    #print position and orientation
    position, orientation = p.getBasePositionAndOrientation(cube_id)

    print(f"Step {i}")
    print("Position:", position)
    print("Orientation:", orientation)

    time.sleep(1 / 240)

p.disconnect()
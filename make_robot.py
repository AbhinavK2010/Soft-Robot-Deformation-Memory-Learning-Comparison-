import os

def generate_soft_worm(num_segments=10):
    urdf_content = """<?xml version="1.0"?>
<robot name="multi_segment_soft_worm">
  
  <material name="blue"><color rgba="0 0.5 0.9 1"/></material>
  <material name="dark_blue"><color rgba="0 0.2 0.6 1"/></material>

  <link name="link0">
    <inertial>
      <mass value="0.2"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
    <visual>
      <geometry><box size="0.1 0.2 0.08"/></geometry>
      <material name="dark_blue"/>
    </visual>
    <collision>
      <geometry><box size="0.1 0.2 0.08"/></geometry>
    </collision>
  </link>
"""

    # Dynamically generate segments and joints
    for i in range(1, num_segments):
        urdf_content += f"""
  <joint name="joint{i}" type="revolute">
    <parent link="link{i-1}"/>
    <child link="link{i}"/>
    <origin xyz="-0.09 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-0.6" upper="0.6" effort="5" velocity="5"/>
  </joint>

  <link name="link{i}">
    <inertial>
      <mass value="0.15"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
    <visual>
      <geometry><box size="0.1 0.18 0.07"/></geometry>
      <material name="blue"/>
    </visual>
    <collision>
      <geometry><box size="0.1 0.18 0.07"/></geometry>
    </collision>
  </link>
"""

    urdf_content += "</robot>"
    
    with open("worm.urdf", "w") as f:
        f.write(urdf_content)
    print(f"Successfully generated a realistic {num_segments}-segment soft worm!")

generate_soft_worm(num_segments=10)
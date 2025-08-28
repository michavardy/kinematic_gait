import mujoco
import mujoco.viewer
import numpy as np
import os
import time

model = mujoco.MjModel.from_xml_path('cube.xml')
data = mujoco.MjData(model)



# Launch GUI viewer (this opens a window you can interact with)
with mujoco.viewer.launch_passive(model, data) as viewer:
    print("MuJoCo GUI running. Press ESC to exit.")
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
        time.sleep(0.01)

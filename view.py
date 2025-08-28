import sys
import mujoco
import mujoco.viewer

def view_model(xml_path: str):
    # Load the model and initialize data
    model = mujoco.MjModel.from_xml_path(xml_path)
    data = mujoco.MjData(model)

    # Launch the viewer in passive mode and just wait
    with mujoco.viewer.launch_passive(model, data) as viewer:
        print(f"Viewing model: {xml_path} — press ESC to close.")
        while viewer.is_running():
            # No simulation steps, just show time 0
            viewer.sync()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python view.py <xml_file>")
        sys.exit(1)

    view_model(sys.argv[1])

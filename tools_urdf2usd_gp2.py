import os
from isaaclab.sim.converters import UrdfConverter, UrdfConverterCfg
from legged_lab.assets import LEGGED_LAB_ROOT_DIR

def main():
   
    urdf_path = f"{LEGGED_LAB_ROOT_DIR}/resources/robots/gp2_new_v4/new_robot.urdf"
    usd_dir = f"{LEGGED_LAB_ROOT_DIR}/gp2_v3/usd"
    usd_file_name = "gp2_v3_simple_collision.usd"

    print(f"===将 URDF 转换为 USD===\n输入: {urdf_path}\n输出: {os.path.join(usd_dir, usd_file_name)}")

    cfg = UrdfConverterCfg(
        asset_path=urdf_path,
        usd_dir=usd_dir,
        usd_file_name=usd_file_name,
        force_usd_conversion=True,
        make_instanceable=True,   
        fix_base=False             
    )

    UrdfConverter(cfg)
    print("-" * 20 + "\n转换完成！")

if __name__ == "__main__":
    main()
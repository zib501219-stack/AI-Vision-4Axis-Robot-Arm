"""MoveIt 2 semantic model generator for the validated four-axis URDF."""
import xml.etree.ElementTree as ET


def gen_srdf():
    r=ET.Element("robot",{"name":"ai_vision_4axis_sorting_robot"})
    ET.SubElement(r,"virtual_joint",{"name":"world_fixed","type":"fixed","parent_frame":"world","child_link":"base_link"})
    arm=ET.SubElement(r,"group",{"name":"manipulator"})
    ET.SubElement(arm,"chain",{"base_link":"base_link","tip_link":"wrist_link"})
    grip=ET.SubElement(r,"group",{"name":"gripper"})
    ET.SubElement(grip,"link",{"name":"gripper_link"}); ET.SubElement(grip,"link",{"name":"tool0"})
    ET.SubElement(r,"end_effector",{"name":"sorting_gripper","parent_link":"wrist_link","group":"gripper","parent_group":"manipulator"})
    home=ET.SubElement(r,"group_state",{"name":"home","group":"manipulator"})
    for j,v in (("j1_base_rotation","0"),("j2_shoulder","0.35"),("j3_elbow","-0.70"),("j4_wrist_roll","0")):
        ET.SubElement(home,"joint",{"name":j,"value":v})
    ready=ET.SubElement(r,"group_state",{"name":"inspection_ready","group":"manipulator"})
    for j,v in (("j1_base_rotation","0"),("j2_shoulder","0.52"),("j3_elbow","-0.35"),("j4_wrist_roll","0")):
        ET.SubElement(ready,"joint",{"name":j,"value":v})
    for a,b in (("base_link","rotary_column"),("rotary_column","upper_arm_link"),("upper_arm_link","forearm_link"),("forearm_link","wrist_link"),("wrist_link","gripper_link"),("gripper_link","tool0")):
        ET.SubElement(r,"disable_collisions",{"link1":a,"link2":b,"reason":"Adjacent"})
    return {"xml":r,"urdf":"ai_vision_4axis.urdf"}

if __name__ == "__main__": pass

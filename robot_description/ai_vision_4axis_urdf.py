"""URDF generator. SI units; REP-103 right-handed frames.

Positive J1 rotates CCW about +Z viewed from above. Positive J2/J3 rotate
about +Y. Positive J4 rolls the tool about +X. Mass/inertia are documented
engineering estimates, not measured CAD mass properties.
"""
import math
import xml.etree.ElementTree as ET


def origin(parent, xyz="0 0 0", rpy="0 0 0"):
    ET.SubElement(parent, "origin", {"xyz": xyz, "rpy": rpy})


def material(parent, name, rgba):
    m=ET.SubElement(parent,"material",{"name":name}); ET.SubElement(m,"color",{"rgba":rgba})


def box_geometry(parent, size):
    g=ET.SubElement(parent,"geometry"); ET.SubElement(g,"box",{"size":size})


def cylinder_geometry(parent, radius, length):
    g=ET.SubElement(parent,"geometry"); ET.SubElement(g,"cylinder",{"radius":str(radius),"length":str(length)})


def inertial(link,mass,xyz,ixx,iyy,izz):
    i=ET.SubElement(link,"inertial"); origin(i,xyz); ET.SubElement(i,"mass",{"value":str(mass)}); ET.SubElement(i,"inertia",{"ixx":str(ixx),"ixy":"0","ixz":"0","iyy":str(iyy),"iyz":"0","izz":str(izz)})


def physical_box(robot,name,size,visual_xyz,mass,inertial_xyz,color):
    link=ET.SubElement(robot,"link",{"name":name})
    v=ET.SubElement(link,"visual"); origin(v,visual_xyz); box_geometry(v,size); material(v,"industrial_orange",color)
    c=ET.SubElement(link,"collision"); origin(c,visual_xyz); box_geometry(c,size)
    sx,sy,sz=map(float,size.split()); ixx=mass*(sy*sy+sz*sz)/12; iyy=mass*(sx*sx+sz*sz)/12; izz=mass*(sx*sx+sy*sy)/12
    inertial(link,mass,inertial_xyz,ixx,iyy,izz)
    return link


def joint(robot,name,jtype,parent,child,xyz,axis=None,lower=None,upper=None,effort=100,velocity=2):
    j=ET.SubElement(robot,"joint",{"name":name,"type":jtype}); ET.SubElement(j,"parent",{"link":parent}); ET.SubElement(j,"child",{"link":child}); origin(j,xyz)
    if axis: ET.SubElement(j,"axis",{"xyz":axis})
    if jtype=="revolute": ET.SubElement(j,"limit",{"lower":str(lower),"upper":str(upper),"effort":str(effort),"velocity":str(velocity)})
    return j


def gen_urdf():
    r=ET.Element("robot",{"name":"ai_vision_4axis_sorting_robot"})
    base=ET.SubElement(r,"link",{"name":"base_link"})
    v=ET.SubElement(base,"visual"); origin(v,"0 0 0.09"); cylinder_geometry(v,.09,.18); material(v,"industrial_orange","0.91 0.35 0 1")
    c=ET.SubElement(base,"collision"); origin(c,"0 0 0.09"); cylinder_geometry(c,.09,.18)
    inertial(base,8.0,"0 0 0.09",.032,.032,.032)
    physical_box(r,"rotary_column","0.11 0.12 0.18","0 0 0.09",4.0,"0 0 0.09","0.91 0.35 0 1")
    physical_box(r,"upper_arm_link","0.23 0.074 0.082","0.115 0 0",1.8,"0.115 0 0","0.91 0.35 0 1")
    physical_box(r,"forearm_link","0.19 0.062 0.068","0.095 0 0",1.2,"0.095 0 0","0.91 0.35 0 1")
    physical_box(r,"wrist_link","0.03 0.07 0.07","0.015 0 0",1.0,"0.015 0 0","0.18 0.2 0.22 1")
    physical_box(r,"gripper_link","0.07 0.08 0.05","0.035 0 0",0.8,"0.035 0 0","0.18 0.2 0.22 1")
    ET.SubElement(r,"link",{"name":"tool0"})
    joint(r,"j1_base_rotation","revolute","base_link","rotary_column","0 0 0","0 0 1",math.radians(-170),math.radians(170),80,2.0)
    joint(r,"j2_shoulder","revolute","rotary_column","upper_arm_link","0 0 0.18","0 1 0",math.radians(-20),math.radians(105),100,1.5)
    joint(r,"j3_elbow","revolute","upper_arm_link","forearm_link","0.23 0 0","0 1 0",math.radians(-120),math.radians(120),60,1.8)
    joint(r,"j4_wrist_roll","revolute","forearm_link","wrist_link","0.19 0 0","1 0 0",math.radians(-175),math.radians(175),20,2.5)
    joint(r,"gripper_mount","fixed","wrist_link","gripper_link","0 0 0")
    joint(r,"tool0_fixed","fixed","gripper_link","tool0","0.07 0 0")
    return r

if __name__ == "__main__": pass

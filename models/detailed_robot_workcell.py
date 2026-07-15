"""Detailed AI-vision 4-axis sorting robot workcell.

Resume baseline: 2 kg payload, 490 mm theoretical reach, target repeatability
plus/minus 0.2 mm. Purchased components are dimensional envelope models.
"""

from math import cos, radians, sin
from build123d import Compound, Location
from engineering_primitives import *

UPPER = 230.0
FOREARM = 190.0
TOOL = 70.0
SHOULDER_Z = 930.0
SHOULDER_ANGLE = 24.0
FOREARM_ANGLE = -18.0


def motor_y(parts, p, body, prefix, power):
    x, y, z = p
    parts.extend([
        bx(body, body, body * .86, (x, y-body*.58, z), prefix+"_servo_body", DARK),
        cy(body*.31, body*.23, (x, y-body*.08, z), prefix+"_motor_pilot", MID),
        bx(body*.72, 8, body*.72, (x, y-body*.15, z), prefix+"_motor_flange", MID),
        bx(body*.38, body*.22, body*.18, (x, y-body*.7, z+body*.48), prefix+"_encoder_connector", DARK),
        bx(body*.28, body*.18, body*.16, (x+body*.27, y-body*.7, z+body*.45), prefix+"_power_connector", DARK),
    ])
    bolt_circle_y(parts, (x, z), body*.27, 4, y-body*.15, prefix+"_motor_mount", 5)


def reducer_joint_y(parts, p, radius, width, prefix):
    x, y, z = p
    parts.extend([
        cy(radius, width, p, prefix+"_outer_housing", ORANGE),
        cy(radius*.82, width+6, p, prefix+"_cross_roller_envelope", DARK),
        cy(radius*.61, width+10, p, prefix+"_harmonic_output", STEEL),
        cy(radius*.27, width+14, p, prefix+"_hollow_shaft", DARK),
        cy(radius*1.14, 8, (x, y+width/2+4, z), prefix+"_output_flange", ORANGE),
        cy(radius*1.14, 8, (x, y-width/2-4, z), prefix+"_rear_flange", ORANGE),
    ])
    bolt_circle_y(parts, (x, z), radius*.88, 10, y+width/2+9, prefix+"_output_bolt", 5)


def arm_link(parts, start, end, width, height, prefix):
    y = start[1]
    parts.extend([
        beam_xz((start[0], y-width*.38, start[2]), (end[0], y-width*.38, end[2]), 10, height, prefix+"_near_side_plate", ORANGE),
        beam_xz((start[0], y+width*.38, start[2]), (end[0], y+width*.38, end[2]), 10, height, prefix+"_far_side_plate", ORANGE),
        beam_xz(start, end, width*.58, 10, prefix+"_top_spine", ORANGE),
        beam_xz((start[0],y,start[2]-height*.36), (end[0],y,end[2]-height*.36), width*.58, 8, prefix+"_lower_spine", ORANGE),
    ])
    for i, t in enumerate((.18, .36, .54, .72, .88), 1):
        x = start[0] + (end[0]-start[0])*t
        z = start[2] + (end[2]-start[2])*t
        parts.append(bx(10, width*.72, height*.7, (x,y,z), f"{prefix}_cross_rib_{i:02d}", ORANGE))
    for i, t in enumerate((.28, .62), 1):
        x = start[0] + (end[0]-start[0])*t
        z = start[2] + (end[2]-start[2])*t
        parts.extend([
            cy(height*.22, 12, (x,y-width*.44,z), f"{prefix}_near_lightening_ring_{i}", DARK),
            cy(height*.22, 12, (x,y+width*.44,z), f"{prefix}_far_lightening_ring_{i}", DARK),
        ])
    parts.append(beam_xz((start[0]+10,y,start[2]+height*.43), (end[0]-10,y,end[2]+height*.43), width*.78, 7, prefix+"_cable_cover", DARK))


def gripper(parts, p):
    x,y,z=p
    parts.extend([
        cx(34, 14, (x,y,z), "tool_change_flange", STEEL),
        bx(54, 82, 46, (x+35,y,z), "electric_gripper_body", DARK),
        bx(48, 14, 12, (x+70,y-25,z), "left_jaw_carriage", STEEL),
        bx(48, 14, 12, (x+70,y+25,z), "right_jaw_carriage", STEEL),
        bx(56, 10, 14, (x+100,y-25,z-10), "left_replaceable_finger", ORANGE),
        bx(56, 10, 14, (x+100,y+25,z-10), "right_replaceable_finger", ORANGE),
        bx(32, 6, 18, (x+126,y-25,z-16), "left_polyurethane_pad", DARK),
        bx(32, 6, 18, (x+126,y+25,z-16), "right_polyurethane_pad", DARK),
        cx(8, 40, (x+40,y,z+2), "gripper_lead_screw", STEEL),
        bx(20, 18, 20, (x+25,y-48,z+18), "gripper_connector", BLUE),
    ])
    for i, yy in enumerate((-32,-16,16,32),1):
        parts.append(cx(2.5, 8, (x+8, y+yy, z), f"tool_flange_bolt_{i}", DARK))


def gen_step():
    p=[]
    # 40-series workbench and feet
    frame_rect(p, -530, 530, -330, 330, 105, 40, "bench_lower")
    frame_rect(p, -530, 530, -330, 330, 720, 40, "bench_upper")
    for i,(x,y) in enumerate(((-530,-330),(-530,330),(530,-330),(530,330)),1):
        p.extend([bx(40,40,615,(x,y,412),f"bench_leg_{i}",MID), cz(32,18,(x,y,86),f"leveling_foot_{i}",DARK)])
    p.extend([
        bx(1120,720,16,(0,0,750),"worktop_steel_plate",LIGHT),
        bx(260,260,18,(-265,0,768),"robot_mounting_plate",DARK),
        bx(430,150,12,(245,-105,770),"infeed_fixture_plate",STEEL),
        bx(310,270,420,(370,245,300),"electrical_cabinet",LIGHT),
        bx(250,10,150,(370,105,360),"electrical_cabinet_door",MID),
        bx(86,40,140,(480,105,590),"hmi_arm",DARK),
        bx(160,35,110,(480,105,665),"hmi_panel",DARK),
        cz(18,20,(430,85,730),"emergency_stop",RED),
    ])
    # base and J1
    p.extend([
        cz(105,18,(-265,0,795),"j1_bottom_flange",ORANGE),
        cz(82,94,(-265,0,850),"j1_rotary_housing",ORANGE),
        cz(66,102,(-265,0,850),"j1_cross_roller_envelope",DARK),
        cz(96,14,(-265,0,904),"j1_output_flange",ORANGE),
        bx(126,116,120,(-265,0,900),"shoulder_pedestal",ORANGE),
        bx(12,150,100,(-320,0,890),"pedestal_left_gusset",ORANGE),
        bx(12,150,100,(-210,0,890),"pedestal_right_gusset",ORANGE),
        bx(92,92,86,(-365,0,850),"j1_400w_servo_envelope",DARK),
        cx(36,34,(-315,0,850),"j1_input_belt_cover",MID),
        bx(70,8,90,(-265,-62,900),"j1_access_cover",DARK),
    ])
    bolt_circle_z(p,(-265,0),84,12,790,"j1_base_bolt",8)
    bolt_circle_z(p,(-265,0),75,10,913,"j1_output_bolt",6)
    # kinematic points
    s=(-265,0,SHOULDER_Z)
    e=(s[0]+UPPER*cos(radians(SHOULDER_ANGLE)),0,s[2]+UPPER*sin(radians(SHOULDER_ANGLE)))
    w=(e[0]+FOREARM*cos(radians(FOREARM_ANGLE)),0,e[2]+FOREARM*sin(radians(FOREARM_ANGLE)))
    reducer_joint_y(p,s,61,96,"j2")
    motor_y(p,s,86,"j2","750W")
    arm_link(p,s,e,74,82,"upper_arm")
    reducer_joint_y(p,e,52,82,"j3")
    motor_y(p,(e[0],e[1]+4,e[2]),72,"j3","400W")
    arm_link(p,e,w,62,68,"forearm")
    # J4 wrist axis along X
    p.extend([
        cx(42,70,w,"j4_wrist_housing",ORANGE),
        cx(33,78,w,"j4_planetary_envelope",DARK),
        bx(62,58,58,(w[0]-44,w[1],w[2]+55),"j4_100w_servo_envelope",DARK),
        bx(12,48,50,(w[0]-10,w[1],w[2]+42),"j4_belt_guard",MID),
    ])
    gripper(p,(w[0]+42,w[1],w[2]))
    cable_chain(p,(-330,-70,900),(e[0]-10,-70,e[2]+70),16,"upper_drag_chain",(16,24,9))
    cable_chain(p,(e[0],-58,e[2]+60),(w[0]-5,-52,w[2]+55),12,"forearm_drag_chain",(14,20,8))
    # camera gantry
    p.extend([
        bx(50,50,760,(210,-250,1145),"camera_left_post",MID),
        bx(50,50,760,(500,-250,1145),"camera_right_post",MID),
        bx(370,50,50,(355,-250,1500),"camera_crossbeam",MID),
        bx(70,60,55,(355,-250,1455),"industrial_camera",DARK),
        cz(28,75,(355,-250,1400),"telecentric_lens",DARK),
        bx(290,180,16,(355,-250,1345),"led_area_light",LIGHT),
    ])
    # four bins and mixed industrial parts
    for i,(x,y,c) in enumerate(((135,150,BLUE),(305,150,GREEN),(475,150,YELLOW),(305,-70,RED)),1):
        p.extend([
            bx(140,120,70,(x,y,810),f"sorting_bin_{i}_base",c),
            bx(140,8,70,(x,y-56,845),f"sorting_bin_{i}_front",c),
            bx(140,8,70,(x,y+56,845),f"sorting_bin_{i}_rear",c),
            bx(8,112,70,(x-66,y,845),f"sorting_bin_{i}_left",c),
            bx(8,112,70,(x+66,y,845),f"sorting_bin_{i}_right",c),
        ])
    for i,(x,y) in enumerate(((160,-105),(220,-105),(280,-105),(340,-105),(400,-105)),1):
        p.append(cz(14+i,16,(x,y,790),f"sample_component_{i}",STEEL))
    # fence, light curtain, status beacon
    for i,(x,y) in enumerate(((-560,-360),(-560,360),(560,-360),(560,360)),1):
        p.append(bx(36,36,980,(x,y,570),f"safety_fence_post_{i}",YELLOW))
    for z in (350,650,950):
        p.extend([bx(1120,20,20,(0,-360,z),f"front_fence_rail_{z}",YELLOW),bx(1120,20,20,(0,360,z),f"rear_fence_rail_{z}",YELLOW)])
    p.extend([
        bx(35,35,720,(-80,-355,720),"light_curtain_emitter",RED),
        bx(35,35,720,(250,-355,720),"light_curtain_receiver",RED),
        bx(28,28,190,(520,315,1130),"status_tower_base",DARK),
        cz(20,45,(520,315,1240),"status_red",RED),
        cz(20,45,(520,315,1195),"status_yellow",YELLOW),
        cz(20,45,(520,315,1150),"status_green",GREEN),
    ])
    return assembly(p,"ai_vision_4axis_robot_workcell_detailed")


if __name__ == "__main__":
    pass

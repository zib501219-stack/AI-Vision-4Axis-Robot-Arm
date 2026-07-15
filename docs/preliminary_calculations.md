# Preliminary engineering calculations

## Reach

`R = 230 + 190 + 70 = 490 mm`.

## J2 design torque

Maximum horizontal-extension static moment includes 2 kg payload at 0.49 m, 1.4 kg wrist/gripper at 0.42 m, 1.2 kg forearm at 0.325 m and 1.8 kg upper arm at 0.115 m.

`M_static = 21.24 N·m`; with dynamic factor 1.6 and service factor 1.4, `M_design = 47.58 N·m`, rounded to **47.7 N·m**.

## J3 design torque

Payload, wrist/gripper and forearm produce approximately `9.27 N·m` static moment. With dynamic factor 1.6 and service factor 1.2, `M_design = 17.8 N·m`.

## Gripper

For a 0.5 kg maximum part, friction coefficient 0.3 and safety factor 3: `F = m g S / μ = 49.1 N`. A **60 N adjustable gripper** is selected.

## Drive baseline

J1 400 W / 80:1 harmonic; J2 750 W / 100:1 harmonic; J3 400 W / 80:1 harmonic; J4 100 W / 20:1 precision planetary. Final motor selection requires acceleration profile and supplier efficiency/backlash data.

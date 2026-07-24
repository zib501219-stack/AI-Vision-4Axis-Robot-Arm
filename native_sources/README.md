# Native CAD source files

This folder contains genuine SolidWorks 2023 part files created from the portfolio design baseline, plus neutral STEP copies for NX and other CAD systems.

Design basis: 2 kg payload, 230 mm upper-arm joint distance, 190 mm forearm joint distance, 70 mm tool offset.

Files:

- `base_mounting_plate.SLDPRT`
- `upper_arm_side_plate.SLDPRT`
- `forearm_side_plate.SLDPRT`
- `modular_gripper_finger.SLDPRT`

The models contain editable sketches and extrusion features. They are original portfolio models; external drawings were used only as general arrangement references.

NX note: the STEP files can be opened and saved as NX `.prt`. Native NX batch feature generation was not committed because the local NX feature-modeling license was unavailable during this build.

## Enhanced key parts

`enhanced_key_parts/` contains the second-pass engineering models:

- base plate with counterbores, locating boss and recessed mounting interface;
- upper-arm and forearm plates with reinforced joint rings and lightening holes;
- stepped modular gripper finger with mounting counterbores and grip grooves;
- one reviewed isometric PNG for every enhanced part;
- editable CadQuery source used to regenerate the STEP files.

The original `.SLDPRT` files are retained as native sketch/extrusion examples. The enhanced STEP files are the more detailed geometry baseline.

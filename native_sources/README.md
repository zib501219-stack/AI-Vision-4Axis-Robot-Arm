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

## Engineering package

`engineering_package/` adds controlled part numbers `RA-001` to `RA-004`, BOM, four DXF drawings, four A3 PDF sheets, an exploded reference assembly STEP, placement data, a reviewed assembly snapshot and a validation note.

The reference assembly is an exploded key-part review layout. Use the repository's main detailed robot assembly for system-level arrangement and motion context.

## Engineering analysis

`engineering_analysis/` adds traceable preliminary checks for the 47.7 N.m J2 design torque, 30 mm J2 joint shaft, bearing reaction, base bolts and 60 N gripper. It also includes bearing-seat fits, pivot fits and a verification matrix that separates verified files from unrun FEA and prototype tests.

## Motion validation

`motion_validation/` contains 3,111 sampled J2/J3 poses, a planar workspace map, singularity flags and a coarse base-clearance screen. The sampled model reproduces the 490 mm theoretical reach. It is an offline kinematic check, not controller or solid-body collision validation.

## Solid overlap screening

`collision_validation/` contains the per-solid bounding boxes and exact common-volume results from the detailed system STEP. The scan found many intersecting pairs, so the detailed STEP is **not released as a collision-free manufacturing assembly**. Some pairs may be intended shaft/hole or fastener fits, while others originate from overlapping solids used to build the visual model. Resolve the listed pairs in a named, constrained native assembly before production use.

`overlap_classification_worklist.csv` adds P1/P2/P3 priorities, inferred mechanism zones, likely geometry categories, required actions and an open/closed review field. These are screening inferences; final acceptance still requires named components and section-view review.

`solid_component_map.csv` now maps all 277 STEP solids back to their parametric-source component names. The order was accepted only after all six bounding-box coordinates matched the exported STEP within 0.001 mm.

`p1_interference_disposition.csv` records an engineering treatment and closure evidence for all 39 P1 pairs. They remain open until native-assembly edits and a rerun provide closure evidence.

## Structural analysis

`structural_analysis/` contains a reproducible 20-element Euler-Bernoulli beam FE check for the upper-arm equivalent section under the 47.7 N.m J2 design moment. The global bending check passes the preliminary stress and deflection limits. This is not a substitute for local 3D analysis of holes, joint rings, contacts and fasteners.

## Native-format status

`native_format_status/` records exactly which SolidWorks, STEP and DXF sources were verified, the NX `-10005` license failure, the enhanced-STEP import limitation and the steps needed to complete a named constrained assembly and 3D solver study on a licensed workstation.

## Production parts V2

`production_parts_v2/` adds controlled parts RA-005 to RA-008: J2 hollow output shaft, J2 output flange, J2 bearing housing and tool-change flange. Every part has a single-solid STEP, editable millimetre DXF, A3 PDF, reviewed isometric snapshot, BOM entry and reproducible generator.

`production_parts_v3/` adds RA-009 to RA-012: J2 motor adapter plate, forearm cross rib, J3 bearing end cover and cable-cover bracket, with the same validated deliverable set.

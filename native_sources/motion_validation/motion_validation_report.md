# Four-axis robot motion-envelope validation

## Inputs

- Upper-arm joint distance: 230 mm
- Forearm joint distance: 190 mm
- Tool offset: 70 mm
- J2 sample range: -20 to 105 degrees
- J3 sample range: -120 to 120 degrees
- Sample count: 3111

## Results

- Maximum sampled shoulder-relative radius: 490.0 mm
- Minimum sampled shoulder-relative radius: 246.4 mm
- The 490 mm theoretical straight reach is reproduced by the sampled model.
- Samples with `abs(sin(J3)) < 0.0872` are flagged as near planar straight/folded singularities.
- A coarse base-clearance flag rejects only poses with X below 80 mm and Z below -80 mm; it is a screening rule, not solid-body collision detection.

## Interpretation

The map is suitable for explaining reach, elbow-up/elbow-down posture and why motion planning should avoid fully straight or folded configurations. J1 and J4 rotations are not included in this planar map. Final collision validation requires the native assembly, tooling, cables, workbench and safety guarding.

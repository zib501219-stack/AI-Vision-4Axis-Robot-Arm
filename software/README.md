# Vision software

`vision_to_robot.py` converts detection centres to workspace coordinates using a measured 3x3 homography and provides an optional Ultralytics YOLO adapter. The included calibration is a runnable demonstration only; replace it with a real chessboard/planar calibration before commanding hardware. ROS 2 integration should publish the resulting target pose to the planning node and enforce workspace/safety limits.

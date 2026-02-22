#!/bin/bash
docker run -it --rm \
  --net=host \
  --privileged \
  -v /dev:/dev \
  -v /home/link/robot_code:/root/ros2_ws/src \
  robot_ros2

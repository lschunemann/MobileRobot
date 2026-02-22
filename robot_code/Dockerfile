FROM ros:humble-ros-base

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-smbus \
    i2c-tools \
    ros-humble-teleop-twist-keyboard \
    ros-humble-rplidar-ros \
    ros-humble-depthai-ros \
    ros-humble-foxglove-bridge \
    && rm -rf /var/lib/apt/lists/*

# Automatically activate ROS 2 in every new terminal
RUN echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
RUN echo "if [ -f /root/ros2_ws/install/setup.bash ]; then source /root/ros2_ws/install/setup.bash; fi" >> ~/.bashrc

# Set the default folder when you enter the container
WORKDIR /root/ros2_ws

#!/bin/bash
set -e

# Source ROS environment
source /opt/ros/humble/setup.bash

# Start turtlesim in background
ros2 run turtlesim turtlesim_node &

# Wait a bit for sim to come up
sleep 2

# If user package exists, build and run it
if [ -d ./src/user_pkg ]; then
  cd /home/sandbox/ws
  colcon build --executor sequential || true
  source install/setup.bash || true

  # Run the user’s node (LLM-generated)
  ros2 run user_pkg user_node || true
else
  echo "No user_pkg found, idle..."
  sleep infinity
fi

# Step 1 — ROS 2 Fundamentals

## 1. Objective

The objective of this step is to understand the basic communication mechanisms of ROS 2 by creating a Python node that publishes distance data.

## 2. ROS 2 Package

The package created for this step is named `rover_basics`.

Main executable:

- `distance_sensor`

Main source file:

- `rover_basics/distance_sensor.py`

## 3. Distance Sensor Node

The `distance_sensor` node publishes distance data.

It uses:

- `rclpy` to create and run the ROS 2 node.
- `std_msgs/msg/Float32` as the message type.
- A publisher connected to the `/distance` topic.
- A timer that triggers the publishing function every second.

For this first implementation, the distance value is simulated and fixed at `1.25`.

The node does not yet read data from a physical sensor.

## 4. ROS 2 Communication

The node publishes messages on the following topic:

- Topic: `/distance`
- Message type: `std_msgs/msg/Float32`
- Publishing frequency: approximately 1 Hz
- Published value: `1.25`

Example message:

```yaml
data: 1.25
```

## 5. Build and Run

Build the package from the ROS 2 workspace:

```bash
cd ~/ros2_ws
colcon build --packages-select rover_basics
source install/setup.bash
```

Run the node:

```bash
ros2 run rover_basics distance_sensor
```

Inspect the published topic from another terminal:

```bash
source ~/ros2_ws/install/setup.bash
ros2 topic echo /distance
```

Inspect the topic information:

```bash
ros2 topic info /distance
```

## 6. What I Learned

- A ROS 2 node is an independent process that performs a specific task.
- A publisher sends messages to a topic.
- A topic allows nodes to exchange data.
- A message type defines the structure of the transmitted data.
- A timer can execute a function periodically.
- `ros2 topic echo` can be used to observe messages published on a topic.

## 7. Validation

The implementation was tested successfully.

The node started correctly and displayed its initialization message. It then published data periodically.

The `/distance` topic was inspected from a second terminal, and repeated messages containing `1.25` were received.

## 8. Evidence

The following screenshots will be added to the repository:

- `screenshots/step-1/distance-sensor-running.png`
- `screenshots/step-1/distance-topic-output.png`

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class DistanceSensor(Node):
    def __init__(self):
        super().__init__('distance_sensor')
        self.get_logger().info("Distance Sensor Node initialized")
        self.publisher_ = self.create_publisher(Float32, 'distance', 10)
        self.timer = self.create_timer(1.0 , self.publish_distance)

    def publish_distance(self):
        self.get_logger().info('Publishing distance...')
        msg= Float32()
        msg.data = 1.25
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)

    node = DistanceSensor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

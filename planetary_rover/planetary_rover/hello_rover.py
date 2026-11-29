import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class HelloRover(Node):
    def __init__(self):
        super().__init__('hello_rover')

        self.publisher_ = self.create_publisher(
            String,
            'rover_status',
            10
        )

        self.timer = self.create_timer(1.0, self.publish_status)

    def publish_status(self):
        msg = String()
        msg.data = 'Rover systems online!'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = HelloRover()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

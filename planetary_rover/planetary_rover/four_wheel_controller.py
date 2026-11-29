import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class FourWheelController(Node):

    def __init__(self):
        super().__init__('four_wheel_controller')

        self.wheels = [
            'front_left',
            'front_right',
            'rear_left',
            'rear_right'
        ]

        self.wheel_publishers = {}

        for wheel in self.wheels:
            topic = f'/model/planetary_rover/joint/{wheel}_joint/cmd_vel'

            self.wheel_publishers[wheel] = self.create_publisher(
                Float64, topic, 10
            )

        self.get_logger().info('Four-wheel controller ready!')

    def drive(self, velocity):
        msg = Float64()
        msg.data = float(velocity)

        for publisher in self.wheel_publishers.values():
            publisher.publish(msg)


def main():
    rclpy.init()
    node = FourWheelController()

    try:
        while rclpy.ok():
            command = input(
                '\nEnter velocity (1 = forward, 0 = stop, -1 = reverse): '
            )

            try:
                velocity = float(command)
                node.drive(velocity)
                node.get_logger().info(
                    f'Command sent: {velocity} rad/s'
                )
            except ValueError:
                print('Enter a valid number.')

    except KeyboardInterrupt:
        pass

    finally:
        node.drive(0.0)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

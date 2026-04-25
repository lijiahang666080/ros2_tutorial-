#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from base_interfaces_demo.msg import Student

class StudentSubscriber(Node):
    def __init__(self):
        super().__init__('student_subscriber_py')
        self.subscription = self.create_subscription(
            Student,
            'student_topic',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        self.get_logger().info(f'收到学生信息: 姓名={msg.name}, 年龄={msg.age}, 身高={msg.height:.2f}m')

def main(args=None):
    rclpy.init(args=args)
    node = StudentSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

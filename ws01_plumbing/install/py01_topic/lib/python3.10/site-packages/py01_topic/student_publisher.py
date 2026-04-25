#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from base_interfaces_demo.msg import Student

class StudentPublisher(Node):
    def __init__(self):
        super().__init__('student_publisher_py')
        self.publisher = self.create_publisher(Student, 'student_topic', 10)
        timer_period = 1.0
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.counter = 0

    def timer_callback(self):
        msg = Student()
        msg.name = f'Student_{self.counter}'
        msg.age = 18 + (self.counter % 10)
        msg.height = 1.60 + (self.counter % 5) * 0.05
        self.publisher.publish(msg)
        self.get_logger().info(f'发布学生信息: 姓名={msg.name}, 年龄={msg.age}, 身高={msg.height:.2f}m')
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = StudentPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

# 导包
#不推荐
""" import rclpy
from rclpy.node import Node

def main(args=None):
    # 初始化ros2客户端
    rclpy.init(args=args)
    
    # 创建节点
    node = Node("helloworld_node")
    
    # 输出日志
    node.get_logger().info("Hello ROS2, 我是第一个Python节点!")
    
    # 设置终端信息（让节点运行一会儿，否则会立即退出）
    rclpy.spin(node)
    
    # 释放资源
    node.destroy_node()
    
    # 关闭rclpy
    rclpy.shutdown()

if __name__ == '__main__':
    main() """

#方式2（推荐）

#自定义类继承
import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__("hello_node_py")
        self.get_logger().info("hello world!(继承的方式)")
def main():

    rclpy.init()
    node = MyNode() 
    rclpy.shutdown()
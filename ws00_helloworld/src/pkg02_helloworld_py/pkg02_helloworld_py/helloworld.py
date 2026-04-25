# 导包
#方式1（不推荐）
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
#导包
from rclpy.node import Node
#自定义类
class MyNode(Node):
    def __init__(self):
        super().__init__("hello_node_py")
        self.get_logger().info("hello world!(继承的方式)")
def main():

    rclpy.init()
    node = MyNode() 
    rclpy.shutdown()


    #问题：初始化与资源释放在程序中


#答：

    #前提：构建的程序可能由若干步骤或阶段组成；
    #初始化--->节点对象--->日志输出--->数据的发布--->数据订阅--->...--->资源释放。

    #不同步骤或阶段之间涉及到数据的传递。

    #怎么实现数据的传递呢？
    #使用Context（上下文）对象，这是一个容器，可以存储数据，也可以从中读取数据。

   # 初始化其实就是要创建Context对象，资源释放就是要销毁Context对象。




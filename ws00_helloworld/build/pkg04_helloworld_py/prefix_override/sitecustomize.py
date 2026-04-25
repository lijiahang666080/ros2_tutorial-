import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/lijiahang/ros2_tutorial/ws00_helloworld/install/pkg04_helloworld_py'

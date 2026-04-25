import os
from setuptools import setup
from glob import glob

package_name = 'py01_topic'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='lijiahang',
    maintainer_email='lijiahang@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'demo01_tarker_str_py = py01_topic.demo01_tarker_str_py:main',
            'demo02_listener_str_py = py01_topic.demo02_listener_str_py:main',
            'demo03_tarker_stu_py = py01_topic.demo03_tarker_stu_py:main',
            'demo04_listener_stu_py = py01_topic.demo04_listener_stu_py:main',
        ],
    },
)

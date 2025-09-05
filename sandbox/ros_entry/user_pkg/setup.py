from setuptools import setup

package_name = 'user_pkg'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    py_modules=['user_node'],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sandbox',
    maintainer_email='sandbox@ros.local',
    description='User-generated ROS2 node',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'user_node = user_node:main',
        ],
    },
)

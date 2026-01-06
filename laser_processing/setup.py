from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'laser_processing'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + "/launch", glob("launch/*")),
        # Include other data files as needed - config, rviz, etc.
        (os.path.join('share', package_name,'config'), glob('rviz/*.rviz')),
        (os.path.join('share', package_name,'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='cse4568',
    maintainer_email='sugheert@buffalo.edu',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Add entry point here
            'crop_lidar_repub = laser_processing.laserscan:main',
        ],
    },
)

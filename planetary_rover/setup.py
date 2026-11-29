from setuptools import find_packages, setup

package_name = 'planetary_rover'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/worlds', ['worlds/mars_world.sdf']),
        ('share/' + package_name + '/models/planetary_rover', ['models/planetary_rover/model.sdf']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Komal Verma',
    maintainer_email='komal6102004@gmail.com',
    description='ROS 2 package for a simulated planetary rover',
    license='All rights reserved',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
	     'hello_rover = planetary_rover.hello_rover:main',
	     'status_subscriber = planetary_rover.status_subscriber:main',
        ],
    },
)

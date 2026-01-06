import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from math import pi

##########################


class CropLidar(Node):

    def __init__(self):
        super().__init__("CropLidar")
        
        self.declare_parameter('crop_distance_min', 0.11999)
        self.declare_parameter('crop_distance_max', 1.5)
        self.declare_parameter('crop_angle_min', 0.0)
        self.declare_parameter('crop_angle_max', pi/2)

        
        crop_angle_min = self.get_parameter('crop_angle_min').get_parameter_value().double_value
        crop_angle_max = self.get_parameter('crop_angle_max').get_parameter_value().double_value

        self.crop_angle_min = min(crop_angle_min % (2 * pi), crop_angle_max % (2 * pi)) #Minimum angle to crop the scan
        self.crop_angle_max = max(crop_angle_min % (2 * pi), crop_angle_max % (2 * pi)) #Maximum angle to crop the scan
        
        self.crop_distance_min = self.get_parameter('crop_distance_min').get_parameter_value().double_value #Minimum distance to crop the scan
        self.crop_distance_max = self.get_parameter('crop_distance_max').get_parameter_value().double_value #Maximum distance to crop the scan
        
        
        self.get_logger().info(f"Crop angles: min={self.crop_angle_min}, max={self.crop_angle_max}")
        self.get_logger().info(f"Crop distances: min={self.crop_distance_min}, max={self.crop_distance_max}")

        
        self.cropped_laser_msg = LaserScan()
        
        self.publisher_ = self.create_publisher(LaserScan, '/cropped_scan', 10)

        # Initialize publishers and subscribers
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.listener_callback,
            10)

        #######################################
        
        
    # Write the callback function
    def listener_callback(self, msg):
        
        
        self.cropped_laser_msg.header = msg.header
        self.cropped_laser_msg.angle_min = self.crop_angle_min
        self.cropped_laser_msg.angle_max = self.crop_angle_max
        self.cropped_laser_msg.angle_increment = msg.angle_increment
        self.cropped_laser_msg.time_increment = msg.time_increment
        self.cropped_laser_msg.scan_time = msg.scan_time
        self.cropped_laser_msg.range_min = self.crop_distance_min
        self.cropped_laser_msg.range_max = self.crop_distance_max
        
        cropped_ranges = []
        cropped_intensities = []
        
        processing_degree = msg.angle_min
        for idx in range(len(msg.intensities)):
            if processing_degree >= self.crop_angle_min and processing_degree <= self.crop_angle_max:
                if msg.ranges[idx] < self.crop_distance_min:
                    cropped_ranges.append(self.crop_distance_min)
                elif msg.ranges[idx] > self.crop_distance_max:
                    cropped_ranges.append(self.crop_distance_max)
                else:
                    cropped_ranges.append(msg.ranges[idx])
                cropped_intensities.append(msg.intensities[idx])
            elif processing_degree > self.crop_angle_max:
                break
            
            processing_degree += msg.angle_increment
        
        self.cropped_laser_msg.ranges = cropped_ranges
        self.cropped_laser_msg.intensities = cropped_intensities
        
        self.publisher_.publish(self.cropped_laser_msg)


#######################################


def main():

    rclpy.init()
    node = CropLidar()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
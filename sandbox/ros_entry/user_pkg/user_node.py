#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math
import time

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        
        # Publisher for turtle velocity commands
        self.velocity_publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Subscriber for turtle pose
        self.pose_subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )
        
        self.current_pose = Pose()
        
        # Timer to periodically send movement commands
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info('Turtle Controller Node has been started!')
        
        # Movement pattern variables
        self.pattern_time = 0.0
        self.pattern_type = "circle"  # "circle", "square", "figure8"
    
    def pose_callback(self, msg):
        """Update current turtle pose"""
        self.current_pose = msg
    
    def control_loop(self):
        """Main control loop - executes movement patterns"""
        twist = Twist()
        
        if self.pattern_type == "circle":
            # Make the turtle move in a circle
            twist.linear.x = 2.0
            twist.angular.z = 1.0
            
        elif self.pattern_type == "square":
            # Make the turtle move in a square pattern
            cycle_time = int(self.pattern_time) % 8
            if cycle_time < 2:
                # Move forward
                twist.linear.x = 2.0
                twist.angular.z = 0.0
            elif cycle_time < 3:
                # Turn 90 degrees
                twist.linear.x = 0.0
                twist.angular.z = 1.57  # ~90 degrees
            elif cycle_time < 5:
                # Move forward
                twist.linear.x = 2.0
                twist.angular.z = 0.0
            elif cycle_time < 6:
                # Turn 90 degrees
                twist.linear.x = 0.0
                twist.angular.z = 1.57
            else:
                # Brief pause
                twist.linear.x = 0.0
                twist.angular.z = 0.0
                
        elif self.pattern_type == "figure8":
            # Make the turtle move in a figure-8 pattern
            if int(self.pattern_time) % 10 < 5:
                twist.linear.x = 2.0
                twist.angular.z = 2.0
            else:
                twist.linear.x = 2.0
                twist.angular.z = -2.0
        
        # Publish the velocity command
        self.velocity_publisher.publish(twist)
        
        # Update pattern time
        self.pattern_time += 0.1
        
        # Log position occasionally
        if int(self.pattern_time * 10) % 50 == 0:  # Every 5 seconds
            self.get_logger().info(f'Turtle position: x={self.current_pose.x:.2f}, y={self.current_pose.y:.2f}, theta={self.current_pose.theta:.2f}')
    
    def move_straight(self, distance, speed=1.0):
        """Move turtle straight for a given distance"""
        twist = Twist()
        twist.linear.x = speed
        
        start_pos = (self.current_pose.x, self.current_pose.y)
        
        while True:
            self.velocity_publisher.publish(twist)
            rclpy.spin_once(self, timeout_sec=0.1)
            
            current_pos = (self.current_pose.x, self.current_pose.y)
            distance_traveled = math.sqrt(
                (current_pos[0] - start_pos[0])**2 + 
                (current_pos[1] - start_pos[1])**2
            )
            
            if distance_traveled >= distance:
                break
        
        # Stop the turtle
        twist.linear.x = 0.0
        self.velocity_publisher.publish(twist)
    
    def rotate(self, angle, angular_speed=1.0):
        """Rotate turtle by a given angle (in radians)"""
        twist = Twist()
        twist.angular.z = angular_speed if angle > 0 else -angular_speed
        
        start_angle = self.current_pose.theta
        
        while True:
            self.velocity_publisher.publish(twist)
            rclpy.spin_once(self, timeout_sec=0.1)
            
            angle_rotated = abs(self.current_pose.theta - start_angle)
            if angle_rotated >= abs(angle):
                break
        
        # Stop rotation
        twist.angular.z = 0.0
        self.velocity_publisher.publish(twist)

def main(args=None):
    print("Starting Turtle Controller Node...")
    rclpy.init(args=args)
    
    try:
        turtle_controller = TurtleController()
        rclpy.spin(turtle_controller)
    except KeyboardInterrupt:
        print("\nShutting down Turtle Controller...")
    finally:
        # Stop the turtle before shutting down
        if 'turtle_controller' in locals():
            stop_twist = Twist()
            turtle_controller.velocity_publisher.publish(stop_twist)
        
        rclpy.shutdown()
        print("Turtle Controller Node stopped.")

if __name__ == '__main__':
    main()

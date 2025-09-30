#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Square(Node):
    def __init__(self):
        super().__init__('draw_square')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.tick)  # 10 Hz
        self.step = 0
        self.count = 0

    def tick(self):
        msg = Twist()
        if self.step % 2 == 0:
            msg.linear.x = 1.5
            msg.angular.z = 0.0
            self.count += 1
            if self.count >= 20:
                self.step += 1; self.count = 0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 1.9
            self.count += 1
            if self.count >= 16:
                self.step += 1; self.count = 0
        self.pub.publish(msg)

def main():
    rclpy.init()
    node = Square()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

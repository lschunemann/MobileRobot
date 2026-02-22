import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

# Import the file you just found
from Raspbot_Lib import Raspbot

class Driver(Node):
    def __init__(self):
        super().__init__('driver')
        
        # Initialize the official driver
        self.car = Raspbot()
        self.car.Ctrl_BEEP_Switch(1) # Beep to confirm start
        self.car.Ctrl_BEEP_Switch(0) # Beep to confirm start
        self.get_logger().info("Driver Connected!")
        
        # Subscribe to standard velocity commands
        self.subscription = self.create_subscription(
            Twist,
            'cmd_vel',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        # 1. Extract Velocities
        vx = msg.linear.x   # Forward (+), Backward (-)
        vy = msg.linear.y   # Left (+), Right (-) [Standard ROS coordinate frame]
        w  = msg.angular.z  # Rotate Left (+)

        # 2. Mecanum Kinematics
        # We need to map ROS velocities to the 4 motor speeds.
        # Motor Layout assumption based on your file comments:
        # 0=L1 (Front Left), 1=L2 (Rear Left)
        # 2=R1 (Front Right), 3=R2 (Rear Right)
        
        # Standard Mecanum Mixing:
        v_fl = vx - vy - w  # Front Left
        v_rl = vx + vy - w  # Rear Left
        v_fr = vx + vy + w  # Front Right
        v_rr = vx - vy + w  # Rear Right

        # 3. Scale to PWM (-255 to 255)
        # We assume 1.0 m/s = 100 PWM (Adjust this 'scale' to make it faster/slower)
        scale = 100.0
        
        # Create list of targets
        speeds = [v_fl, v_rl, v_fr, v_rr]
        
        # Send to Motors using the handy 'Ctrl_Muto' function
        # It takes (ID, Speed -255 to 255) and handles direction automatically
        
        # Motor 0 (L1 - Front Left)
        self.car.Ctrl_Muto(0, int(speeds[0] * scale))
        
        # Motor 1 (L2 - Rear Left)
        self.car.Ctrl_Muto(1, int(speeds[1] * scale))
        
        # Motor 2 (R1 - Front Right)
        self.car.Ctrl_Muto(2, int(speeds[2] * scale)) 
        
        # Motor 3 (R2 - Rear Right)
        self.car.Ctrl_Muto(3, int(speeds[3] * scale))

    def on_shutdown(self):
        self.car.Ctrl_Car(0, 0, 0)
        self.car.Ctrl_Car(1, 0, 0)
        self.car.Ctrl_Car(2, 0, 0)
        self.car.Ctrl_Car(3, 0, 0)

def main(args=None):
    rclpy.init(args=args)
    node = Driver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.on_shutdown()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
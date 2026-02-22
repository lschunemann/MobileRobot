#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/laser_scan.hpp"
#include "nav_msgs/msg/occupancy_grid.hpp"
#include <cmath>

class LocalMapper : public rclcpp::Node
{
public:
    LocalMapper() : Node("local_mapper")
    {
        publisher_ = this->create_publisher<nav_msgs::msg::OccupancyGrid>("/local_map", 10);

        map_msg_.header.frame_id = "laser_frame"; // Tell Foxglove where the map is
        map_msg_.header.stamp = this->now();

        float resolution = 0.05; // 5 cm per cell
        int width = 100;         // 200 cells wide (5 meters)
        int height = 100;        // 200 cells high (5 meters)
        
        map_msg_.info.resolution = resolution;
        map_msg_.info.width = width;
        map_msg_.info.height = height;
        
        // Set the origin of the map so the robot is in the exact center
        map_msg_.info.origin.position.x = -(width * resolution) / 2.0;
        map_msg_.info.origin.position.y = -(height * resolution) / 2.0;

        map_msg_.data.assign(width * height, -1);

        subscription_ = this->create_subscription<sensor_msgs::msg::LaserScan>(
            "/scan", 10, std::bind(&LocalMapper::scan_callback, this, std::placeholders::_1));
    }

private:
    void scan_callback(const sensor_msgs::msg::LaserScan::SharedPtr msg)
    {
        map_msg_.header.stamp = this->now();

        int width = map_msg_.info.width;
        int height = map_msg_.info.height;
        float resolution = map_msg_.info.resolution;
        
        for(size_t i=0; i < msg->ranges.size(); ++i){
            if(std::isinf(msg->ranges[i])){continue;}

            float theta = msg->angle_min + i * msg->angle_increment;
            float range = msg->ranges[i];
            float x = range * std::cos(theta);
            float y = range * std::sin(theta);
            
            int pixel_x = width / 2 + x / resolution;
            int pixel_y = height / 2 + y / resolution;

            if (pixel_x >= 0 && pixel_x < width && pixel_y >= 0 && pixel_y < height) {
                
                int index = pixel_x + width * pixel_y;
                map_msg_.data[index] = 100;
            }
        }
        publisher_->publish(map_msg_);
    }

    rclcpp::Subscription<sensor_msgs::msg::LaserScan>::SharedPtr subscription_;
    rclcpp::Publisher<nav_msgs::msg::OccupancyGrid>::SharedPtr publisher_;

    nav_msgs::msg::OccupancyGrid map_msg_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<LocalMapper>());
    rclcpp::shutdown();
    return 0;
}

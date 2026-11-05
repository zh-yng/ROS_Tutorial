from geometry_msgs.msg import Pose, Point
import numpy as np

class TutorialTopic_3_2:
    def __init__(self):
        ## TODO: Q3.2.a Linear Coordinate Conventions
        self.red_buoy_location = Pose(
            position=Point(x=2.0, y=3.0, z=0.1)
        )
        self.yellow_buoy_location = Pose(
            position=Point(x=-3.0, y=1.0, z=0.1)
        )

        ## TODO: Q3.2.b Angular Coordinate Convention
        self.red_buoy_angle = 0.0
        self.yellow_buoy_angle = 0.0

        ### STUDENT CODE HERE

        r_pos = self.red_buoy_location.position
        y_pos = self.yellow_buoy_location.position

        self.red_buoy_angle = np.arctan2(r_pos.y, r_pos.x)
        self.yellow_buoy_angle = np.arctan2(y_pos.y, y_pos.x)

        ### END STUDENT CODE

from cadbuildr.foundation import show
from cadbuildr.stdlib.bearings import DeepGrooveBearing


class BallBearing626D(DeepGrooveBearing):
    # Key dimensions of the 626D ball bearing
    OUTER_DIAMETER = 19  # mm
    INNER_DIAMETER = 6  # mm
    HEIGHT = 6  # mm

    def __init__(self):
        super().__init__(model="626")


if __name__ == "__main__":
    ball_bearing = BallBearing626D()
    show(ball_bearing)

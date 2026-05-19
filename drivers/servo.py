class Servos:

    def __init__(
        self,
        pca,
        min_us=500,
        max_us=2500,
        degrees=180,
        freq=50
    ):

        self.pca = pca

        self.min_us = min_us
        self.max_us = max_us

        self.degrees = degrees

        self.freq = freq


    def position(
        self,
        index,
        degrees=None
    ):

        if degrees is None:
            return

        us = (
            self.min_us
            +
            (
                (
                    self.max_us
                    - self.min_us
                )
                *
                degrees
            )
            /
            self.degrees
        )

        pulse = int(
            us
            *
            self.freq
            *
            4096
            /
            1000000
        )

        self.pca.pwm(
            index,
            0,
            pulse
        )
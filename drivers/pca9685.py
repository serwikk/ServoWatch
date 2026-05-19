from machine import I2C
import ustruct


class PCA9685:

    def __init__(self, i2c, address=0x40):

        self.i2c = i2c
        self.address = address

        self.reset()

        self.freq(50)


    def reset(self):

        self.i2c.writeto_mem(
            self.address,
            0x00,
            b'\x00'
        )


    def freq(self, freq=None):

        if freq is None:
            return

        prescale = int(
            (25000000.0 / (4096 * freq)) - 1
        )

        old_mode = self.i2c.readfrom_mem(
            self.address,
            0x00,
            1
        )[0]

        sleep_mode = (
            old_mode & 0x7F
        ) | 0x10

        self.i2c.writeto_mem(
            self.address,
            0x00,
            bytes([sleep_mode])
        )

        self.i2c.writeto_mem(
            self.address,
            0xFE,
            bytes([prescale])
        )

        self.i2c.writeto_mem(
            self.address,
            0x00,
            bytes([old_mode])
        )

        self.i2c.writeto_mem(
            self.address,
            0x00,
            bytes([old_mode | 0xA1])
        )


    def pwm(self, channel, on, off):

        reg = 0x06 + (4 * channel)

        data = ustruct.pack(
            "<HH",
            on,
            off
        )

        self.i2c.writeto_mem(
            self.address,
            reg,
            data
        )
import serial
import time

class JarvisHardware:

    def __init__(self, port="COM3", baud_rate=9600):

        self.arduino = serial.Serial(
            port=port,
            baudrate=baud_rate,
            timeout=2
        )

        # Allow Arduino to reset after connecting
        time.sleep(2)

        self.arduino.reset_input_buffer()

        print("JARVIS hardware connected.")

    def send_command(self, command):

        self.arduino.write(
            (command + "\n").encode("utf-8")
        )

        response = self.arduino.readline().decode(
            "utf-8", errors="replace"
        ).strip()

        return response

    def ping(self):
        return self.send_command("PING")

    def set_angle(self, angle):

        if not isinstance(angle, int) or isinstance(angle, bool):
            raise ValueError("Angle must be an integer.")

        if not 40 <= angle <= 140:
            raise ValueError("Angle must be between 40 and 140.")

        return self.send_command(f"PAN:{angle}")

    def look_left(self):
        return self.set_angle(40)

    def look_right(self):
        return self.set_angle(140)

    def look_center(self):
        return self.set_angle(90)

    def shake_head(self):

        for _ in range(3):
            self.set_angle(60)
            time.sleep(0.3)

            self.set_angle(120)
            time.sleep(0.3)

        self.look_center()

    def close(self):
        self.arduino.close()

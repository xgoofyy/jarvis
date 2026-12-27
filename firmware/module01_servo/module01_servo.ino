#include <Servo.h>

Servo headServo;

const int SERVO_PIN = 9;

void setup() {
  headServo.attach(SERVO_PIN);
  headServo.write(40);
  delay(500);
}

void loop() {
  for (int i = 40; i <= 140; i++) {
    headServo.write(i);
    delay(20);
  }

  for (int i = 140; i >= 40; i--) {
    headServo.write(i);
    delay(20);
  }

}

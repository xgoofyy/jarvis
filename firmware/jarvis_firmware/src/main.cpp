#include <Arduino.h>
#include <Servo.h>

Servo headServo;

const int SERVO_PIN = 9;
const int MIN_ANGLE = 40;
const int MAX_ANGLE = 140;

void setup() {
    Serial.begin(9600);

    headServo.attach(SERVO_PIN);
    headServo.write(90);

    Serial.println("JARVIS READY");
}

void loop() {

    if (Serial.available() == 0) {
        return;
    }

    String command = Serial.readStringUntil('\n');
    command.trim();

    // Connection test
    if (command == "PING") {
        Serial.println("PONG");
    }

    // Servo positioning command
    else if (command.startsWith("PAN:")) {

        String value = command.substring(4);

        // Validate numeric input
        if (value.length() == 0 || value.length() > 3) {
            Serial.println("ERROR: INVALID ANGLE");
            return;
        }

        bool validNumber = true;

        for (unsigned int i = 0; i < value.length(); i++) {
            if (!isDigit(value[i])) {
                validNumber = false;
                break;
            }
        }

        if (!validNumber) {
            Serial.println("ERROR: INVALID ANGLE");
            return;
        }

        int angle = value.toInt();

        // Validate servo range
        if (angle >= MIN_ANGLE && angle <= MAX_ANGLE) {

            headServo.write(angle);

            Serial.print("OK:");
            Serial.println(angle);

        } else {
            Serial.println("ERROR: INVALID ANGLE");
        }
    }

    // Unknown commands
    else {
        Serial.println("ERROR: UNKNOWN COMMAND");
    }
}

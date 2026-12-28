#include <Arduino.h>

void setup() {
    Serial.begin(9600);
    Serial.println("JARVIS READY");
}

void loop() {
    if (Serial.available() > 0) {
        String command = Serial.readStringUntil('\n');
        command.trim();

        if (command == "PING") {
            Serial.println("PONG");
        } 
        else {
            Serial.println("ERROR: UNKNOWN COMMAND");
        }
    }
}
# Engineering Log

## December 27, 2026 — Initial Hardware Prototype

Established the initial hardware foundation using an Arduino Mega 2560 and an SG90 servo motor.

Implemented basic angular positioning and incremental movement to evaluate the feasibility of a motorized robotic head.

### Technical Challenges

Encountered serial communication issues during initial firmware deployment through COM3. Communication was subsequently restored, allowing successful firmware deployment and motor testing. The underlying cause remains unconfirmed.

### Next Steps

Develop a bidirectional serial communication interface between the embedded controller and a Python-based application. This will allow higher-level software to dynamically control hardware behavior without requiring firmware changes.

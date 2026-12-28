from hardware import JarvisHardware
import time

def main():

    jarvis = JarvisHardware()

    try:

        print("\nTesting JARVIS hardware...\n")

        # Verify Arduino connection
        print("Connection:", jarvis.ping())

        time.sleep(1)

        # Test left movement
        print("Looking left:", jarvis.look_left())

        time.sleep(1)

        # Test right movement
        print("Looking right:", jarvis.look_right())

        time.sleep(1)

        # Return to center
        print("Returning to center:", jarvis.look_center())

        time.sleep(1)

        # Test expressive movement
        print("Shaking head...")
        jarvis.shake_head()

        print("\nHardware test complete.")

    finally:
        jarvis.close()

if __name__ == "__main__":
    main()

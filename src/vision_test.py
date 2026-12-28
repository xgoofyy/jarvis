from vision import JarvisVision

def main():

    jarvis_vision = JarvisVision()

    try:
        jarvis_vision.run()

    except KeyboardInterrupt:
        print("\nStopping JARVIS vision system...")

    finally:
        jarvis_vision.close()


if __name__ == "__main__":
    main()

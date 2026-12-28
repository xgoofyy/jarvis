import cv2

class JarvisVision:

    def __init__(self, camera_index=1):

        # Initialize webcam
        self.camera = cv2.VideoCapture(camera_index)

        if not self.camera.isOpened():
            raise RuntimeError("Unable to access webcam.")

        # Load pretrained Haar Cascade face detector
        cascade_path = (
            cv2.data.haarcascades
            + "haarcascade_frontalface_default.xml"
        )

        self.face_detector = cv2.CascadeClassifier(
            cascade_path
        )

        if self.face_detector.empty():
            raise RuntimeError("Unable to load face detector.")

        print("JARVIS vision system initialized.")

    def detect_faces(self, frame):

        # Convert image to grayscale
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Detect faces
        faces = self.face_detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=7,
            minSize=(60, 60)
        )

        return faces

    def run(self):

        print("Starting face detection...")
        print("Press Q to exit.")

        while True:

            # Capture webcam frame
            success, frame = self.camera.read()

            if not success:
                print("Unable to read webcam frame.")
                break

            # Mirror the image
            frame = cv2.flip(frame, 1)

            # Get frame dimensions
            height, width = frame.shape[:2]

            # Calculate frame center
            frame_center_x = width // 2
            frame_center_y = height // 2

            # Detect faces
            faces = self.detect_faces(frame)

            # Draw frame center
            cv2.circle(
                frame,
                (frame_center_x, frame_center_y),
                5,
                (255, 0, 0),
                -1
            )

            # Process detected faces
            for (x, y, w, h) in faces:

                # Calculate face center
                face_center_x = x + w // 2
                face_center_y = y + h // 2

                # Draw bounding box
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                # Draw face center
                cv2.circle(
                    frame,
                    (face_center_x, face_center_y),
                    5,
                    (0, 0, 255),
                    -1
                )

                # Calculate offset from frame center
                offset_x = face_center_x - frame_center_x
                offset_y = face_center_y - frame_center_y

                # Display coordinates
                cv2.putText(
                    frame,
                    f"Face: ({face_center_x}, {face_center_y})",
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

                print(
                    f"Face offset: X={offset_x}, Y={offset_y}"
                )

            # Display detection count
            cv2.putText(
                frame,
                f"Faces detected: {len(faces)}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            # Display webcam feed
            cv2.imshow(
                "JARVIS - Vision System",
                frame
            )

            # Exit when Q is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        self.close()

    def close(self):

        self.camera.release()
        cv2.destroyAllWindows()

        print("\nJARVIS vision system stopped.")
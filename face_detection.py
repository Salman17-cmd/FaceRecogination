import cv2

def main():
    # Load the pre-trained Haar Cascade classifier for face detection
    # cv2.data.haarcascades provides the path to the data files installed with opencv-python
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print("Error: Could not load face cascade classifier.")
        return

    # Initialize the webcam with DirectShow backend for better compatibility
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Face detection started. Press 'q' or 'ESC' to exit.")

    while True:
        # Capture frame-by-frame from webcam
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture image.")
            break

        # Convert the frame to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces in the grayscale image
        # scaleFactor: Parameter specifying how much the image size is reduced at each image scale.
        # minNeighbors: Parameter specifying how many neighbors each candidate rectangle should have to retain it.
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        # Draw a rectangle around the faces
        for (x, y, w, h) in faces:
            # Draw blue rectangle (BGR: 255, 0, 0) with thickness 2
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.putText(frame, 'Face Detected', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        # Add "Press 'Q' to Exit" instruction at the top-left of the frame
        cv2.putText(frame, "Press 'Q' or 'ESC' to Exit", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Display the resulting frame
        cv2.imshow('Face Recognition Program - Press Q to Quit', frame)

        # Check for user input to exit
        # 1ms delay, wait for 'q', 'ESC' (27), or 'x'
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27 or key == ord('x'):
            break

    # When everything is done, release the capture and destroy windows
    cap.release()
    cv2.destroyAllWindows()
    print("Program closed.")

if __name__ == "__main__":
    main()

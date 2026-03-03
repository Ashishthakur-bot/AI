# Face authentication temporarily disabled

def authenticate():
    print("Face unlock is disabled")
    return True



'''import os

# Try importing face libraries safely
try:
    import face_recognition
    import cv2
    FACE_AVAILABLE = True
except:
    FACE_AVAILABLE = False


def authenticate():

    # If face system not installed → allow access
    if not FACE_AVAILABLE:
        print("Face unlock not available. Skipping authentication.")
        return True

    try:
        print("Starting Face Authentication...")

        # Load owner image
        owner_path = "data/owner.jpg"

        if not os.path.exists(owner_path):
            print("Owner face not found. Skipping authentication.")
            return True

        owner_image = face_recognition.load_image_file(owner_path)
        owner_encoding = face_recognition.face_encodings(owner_image)

        if len(owner_encoding) == 0:
            print("No face found in owner.jpg")
            return False

        owner_encoding = owner_encoding[0]

        # Start webcam
        cap = cv2.VideoCapture(0)

        print("Look at the camera...")

        success = False

        for _ in range(50):

            ret, frame = cap.read()
            if not ret:
                continue

            rgb = frame[:, :, ::-1]

            faces = face_recognition.face_encodings(rgb)

            for face in faces:
                match = face_recognition.compare_faces([owner_encoding], face)

                if match[0]:
                    success = True
                    break

            if success:
                break

        cap.release()

        if success:
            print("Face recognized. Access granted.")
            return True
        else:
            print("Face not recognized.")
            return False

    except Exception as e:
        print("Face system error:", e)
        return True'''
import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def detect_faces(gray_frame):
    return face_cascade.detectMultiScale(gray_frame, 1.3, 5)

def match_face(face_img, known_faces):
    for k in known_faces:
        try:
            resized = cv2.resize(face_img, (100, 100))
            ref = cv2.resize(k["image"], (100, 100))

            diff = cv2.absdiff(resized, ref)
            score = diff.mean()

            if score < 60:   # threshold
                return k["name"]
        except:
            continue

    return "Unknown"

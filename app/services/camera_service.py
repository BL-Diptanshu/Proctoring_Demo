import cv2
from app.services.face_service import detect_faces, match_face
from app.services.mongo_service import load_faces_from_db

known_faces = load_faces_from_db()

def gen_frames():
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        faces = detect_faces(frame)

        if len(faces) > 1:
            cv2.putText(frame, "⚠ Multiple Faces Detected",
                        (20,40), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,0,255), 2)

        for (x,y,w,h) in faces:
            face_img = frame[y:y+h, x:x+w]
            name = match_face(face_img, known_faces)

            color = (0,255,0) if name != "Unknown" else (0,0,255)
            cv2.rectangle(frame, (x,y), (x+w,y+h), color, 2)
            cv2.putText(frame, name, (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        _, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (b"--frame\r\n"
               b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n")

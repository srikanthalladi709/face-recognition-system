import cv2
import face_recognition
import pickle

# Load saved face data
with open("face_data.pkl", "rb") as f:
    data = pickle.load(f)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb)
    face_encodings = face_recognition.face_encodings(rgb, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

        matches = face_recognition.compare_faces(data["encodings"], face_encoding)
        name = "Not Found"

        face_distances = face_recognition.face_distance(data["encodings"], face_encoding)

        if len(face_distances) > 0:
            best_match_index = face_distances.argmin()

            if matches[best_match_index]:
                name = data["names"][best_match_index]

        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(frame, name, (left, top-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

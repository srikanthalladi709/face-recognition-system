import cv2
import os

# Take person name as input
name = input("Enter person name: ")

# Create folder path
dataset_path = "dataset"
person_path = os.path.join(dataset_path, name)

# Create folder if not exists
if not os.path.exists(person_path):
    os.makedirs(person_path)
    print(f"[INFO] Folder created for {name}")
else:
    print(f"[INFO] Folder already exists for {name}")

# Start webcam
cap = cv2.VideoCapture(0)

count = 0
max_images = 10   # number of images to capture

print("[INFO] Starting camera... Look at camera")

while True:
    ret, frame = cap.read()
    
    if not ret:
        break

    cv2.imshow("Capture Images", frame)

    key = cv2.waitKey(1)

    # Press 's' to capture image
    if key == ord('s'):
        img_path = os.path.join(person_path, f"{count}.jpg")
        cv2.imwrite(img_path, frame)
        print(f"[INFO] Saved {img_path}")
        count += 1

    # Stop after capturing enough images
    if count >= max_images:
        break

    # Press 'q' to quit early
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("[INFO] Image capture completed!")

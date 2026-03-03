from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

def see():

    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()

    results = model(frame)

    objects = []

    for r in results:
        for box in r.boxes:
            objects.append(r.names[int(box.cls)])

    cam.release()
    return objects
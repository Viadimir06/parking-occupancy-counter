import cv2
import pickle
import cvzone

try:
    with open('CarParkPos.pkl', 'rb') as f:
        posList = pickle.load(f)
except:
    posList = []

width, height = 20, 40

cap = cv2.VideoCapture('carpark.mp4')
if not cap.isOpened():
    print("Ошибка открытия видеофайла!")
    exit()


def processImage(img):
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)
    _, imgThreshold = cv2.threshold(imgBlur, 80, 255, cv2.THRESH_BINARY_INV)
    return imgThreshold


def checkParkingSpaces(imgThreshold):
    freeSpaces = 0
    imgResult = img.copy()

    for pos in posList:
        x, y = pos[0], pos[1]

        imgCrop = imgThreshold[y:y + height, x:x + width]

        count = cv2.countNonZero(imgCrop)

        if count < 17:
            color = (0, 255, 0)
            freeSpaces += 1
        else:
            color = (0, 0, 255)

        cv2.rectangle(imgResult, (x, y), (x + width, y + height), color, 2)

        cvzone.putTextRect(imgResult, str(count), (x, y + height - 10),
                           scale=0.6, thickness=1, offset=3, colorR=color)

    cvzone.putTextRect(imgResult, f"Free: {freeSpaces}/{len(posList)}",
                       (50, 50), scale=2, thickness=2, offset=10, colorR=(0, 200, 0))

    return imgResult


while True:
    if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    success, img = cap.read()

    imgThreshold = processImage(img)
    imgResult = checkParkingSpaces(imgThreshold)

    cv2.imshow("Parking Detection", imgResult)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
import cv2
import pickle

img = cv2.imread("carparkimg.jpg")
width, height = 10, 20
posList = []
try:
    with open('CarParkPos.pkl', 'rb') as f:
        posList = pickle.load(f)
except:
    posList = []
def mouseClick(events, x, y, flags, params):
    global posList
    if events == cv2.EVENT_LBUTTONDOWN:
        posList.append((x, y))
    elif events == cv2.EVENT_RBUTTONDOWN:
        for i, pos in enumerate(posList):
            x1, y1 = pos
            if x1 < x <x1 + width and y1 < y < y1 + height:
                posList.pop(i)
    with open('CarParkPos.pkl', 'wb') as f:
        pickle.dump(posList, f)
while True:
    for pos in posList:
        cv2.rectangle(img, pos, (pos[0] + width, pos[1] + height), (255, 0, 255), 2)
    #cv2.rectangle(img,(94,15),(130, 83),(255,0,255),2)
    cv2.imshow("Image",img)
    cv2.setMouseCallback("Image", mouseClick)
    key = cv2.waitKey(1)
    if key == 27:
        break


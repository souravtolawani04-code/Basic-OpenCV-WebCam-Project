import cv2
capture = cv2.VideoCapture(0)

while True:
    ret,frame = capture.read()

    if not ret:
        print("loading the image")
        break
    else :
        cv2.imshow("webcam feed",frame)
        if cv2.waitKey(1) & 0xff == ord("s"):
            print("quiting")
            break
cap.release()
cv2.destroyAllWindows()

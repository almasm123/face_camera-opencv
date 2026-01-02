import cv2

face_cascade = cv2.CascadeClassifier("haarcascade_frontalcatface.xml")

cap = cv2.VideoCapture(0)
while 1:  # using True instead of 1 is more pythonic
    ret, img = cap.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x,y), (x+w, y+h), (255,0,0), 2)
        font = cv2.FONT_HERSHEY_SIMPLEX 
        cv2.putText(img, 'ALMAS', (200,200), font, 2, (255,0,0), 2, cv2.LINE_AA)
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = img[y:y+h, x:x+w]

    # These should not be inside the for loop
    cv2.imshow('img', img)
    k = cv2.waitKey(30) & 0xff
    if k == 27:
        break

# These should not be inside the while loop
cap.release()
cv2.destroyAllWindows() 
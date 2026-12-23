import cv2

cap=cv2.VideoCapture(r"C:\Users\ashwi\Videos\Captures\Sekiro 2026-03-28 05-01-57.mp4")

if not cap.isOpened():
    print("Error opening video")
    exit()

fps=cap.get(cv2.CAP_PROP_FPS)
width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

while True:
    ret,frame=cap.read()

    if not ret:
        break

    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gauss=cv2.GaussianBlur(gray,(9,9),0)
    edged=cv2.Canny(gauss,30,130)

    cv2.imshow("Processed",frame)
    cv2.imshow("With Edges",edged)

    if cv2.waitKey(25) & 0xFF==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
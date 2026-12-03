
import cv2

def scan_qr():

    camera = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    print("QR Scanner Started!")
    print("Press Q to quit.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Camera not found!")
            break

        data, points, _ = detector.detectAndDecode(frame)

        if points is not None:
            points = points.astype(int)
            cv2.polylines(frame, [points], True, (0, 255, 0), 3)

            if data:
                print("QR Data:", data)

        cv2.imshow("QR Code Scanner", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

scan_qr()

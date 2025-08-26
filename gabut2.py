import cv2
# Muat classifier untuk deteksi wajah
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
# Buka kamera
cap = cv2.VideoCapture(0)
while True:
    # Baca frame dari kamera
    ret, frame = cap.read()
    if not ret:
        break
    # Konversi frame ke grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Deteksi wajah
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    # Gambar kotak di sekitar wajah yang terdeteksi
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    # Tampilkan frame dengan deteksi wajah
    cv2.imshow('Face Detection', frame)
    # Tekan 'q' untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Lepaskan kamera dan tutup jendela
cap.release()

import cv2
import matplotlib.pyplot as plt

# putanje
image_path = "PV01/PV01_Rooftop_Brick/PV01_324942_1203839.bmp"
label_path = "PV01/PV01_Rooftop_Brick/PV01_324942_1203839.txt"

# učitaj sliku
img = cv2.imread(image_path)
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

h, w, _ = img.shape

# učitaj labele
with open(label_path, "r") as f:
    for line in f:
        _, xc, yc, bw, bh = map(float, line.split())

        # YOLO → pikseli
        x = int((xc - bw/2) * w)
        y = int((yc - bh/2) * h)
        bw = int(bw * w)
        bh = int(bh * h)

        # nacrtaj box
        cv2.rectangle(img, (x, y), (x + bw, y + bh), (255, 0, 0), 2)

# prikaži sliku
plt.imshow(img)
plt.axis("off")
plt.title("YOLO bounding box")
plt.show()

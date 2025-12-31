import cv2
import matplotlib.pyplot as plt

img = cv2.imread("PV01/PV01_Rooftop_Brick/PV01_324942_1203839.bmp")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

height, width, channels = img.shape

print(f"Visina slike: {height} px")
print(f"Širina slike: {width} px")
print(f"Broj kanala: {channels}")


plt.imshow(img_rgb)
plt.axis('off')
plt.title("Slika")
plt.show()

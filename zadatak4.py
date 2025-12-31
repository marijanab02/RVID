import cv2
import os
import matplotlib.pyplot as plt

# Dataset struktura
DATASET = {
    "Brick roof": "PV01/PV01_Rooftop_Brick",
    "Flat concrete roof": "PV01/PV01_Rooftop_FlatConcrete",
    "Steel tile roof": "PV01/PV01_Rooftop_SteelTile"
}

total_images = 0
total_objects = 0
instances_per_class = {}

# obrada svakog foldera
for class_name, folder in DATASET.items():
    images_count = 0
    object_count = 0

    for file in os.listdir(folder):
        if file.endswith("_label.bmp"):
            label_path = os.path.join(folder, file)

            label = cv2.imread(label_path, cv2.IMREAD_GRAYSCALE)
            _, binary = cv2.threshold(label, 1, 255, cv2.THRESH_BINARY)

            contours, _ = cv2.findContours(
                binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )

            object_count += len(contours)

        elif file.endswith(".bmp"):
            images_count += 1

    instances_per_class[class_name] = object_count
    total_images += images_count
    total_objects += object_count

# --- ISPIS ---
print("UKUPNO SLIKA:", total_images)
print("UKUPNO ANOTIRANIH OBJEKATA:", total_objects)
print("\nBROJ INSTANCI PO KLASI:")
for k, v in instances_per_class.items():
    print(f"{k}: {v}")


classes = list(instances_per_class.keys())
values = list(instances_per_class.values())

plt.figure(figsize=(7, 5))
plt.bar(classes, values)
plt.title("Broj solarnih panela po tipu krova")
plt.xlabel("Klasa (tip krova)")
plt.ylabel("Broj instanci")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()
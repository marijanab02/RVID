import cv2
import os
import csv
from skimage.feature import hog

PATCH_DIRS = {
    "positive": 1,
    "negative": 0
}

FEATURES = []
LABELS = []

for folder, label in PATCH_DIRS.items():
    path = os.path.join("patches", folder)

    for file in os.listdir(path):
        img_path = os.path.join(path, file)

        img = cv2.imread(img_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        hog_vec = hog(
            gray,
            pixels_per_cell=(8, 8),
            cells_per_block=(2, 2),
            orientations=9,
            feature_vector=True
        )

        FEATURES.append(hog_vec)
        LABELS.append(label)

print("Primjer HOG vektora:")
print(FEATURES[0])
print(f"Duljina vektora: {len(FEATURES[0])}")

with open("hog_features.csv", "w", newline="") as f:
    writer = csv.writer(f)

    header = [f"f{i}" for i in range(len(FEATURES[0]))]
    header.append("label")
    writer.writerow(header)

    for feat, lab in zip(FEATURES, LABELS):
        writer.writerow(list(feat) + [lab])

print("CSV spremljen: hog_features.csv")
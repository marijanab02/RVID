import cv2
import os
import random

DATASET_FOLDERS = [
    "PV01/PV01_Rooftop_Brick",
    "PV01/PV01_Rooftop_FlatConcrete",
    "PV01/PV01_Rooftop_SteelTile"
]

PATCH_SIZE = 64
MAX_POS = 200
MAX_NEG = 200

pos_count = 0
neg_count = 0

os.makedirs("patches/positive", exist_ok=True)
os.makedirs("patches/negative", exist_ok=True)


def yolo_to_bbox(line, w, h):
    _, xc, yc, bw, bh = map(float, line.split())
    x = int((xc - bw / 2) * w)
    y = int((yc - bh / 2) * h)
    bw = int(bw * w)
    bh = int(bh * h)
    return x, y, bw, bh


for folder in DATASET_FOLDERS:
    for file in os.listdir(folder):

        if not file.endswith(".bmp"):
            continue

        img_path = os.path.join(folder, file)
        label_path = img_path.replace(".bmp", ".txt")

        if not os.path.exists(label_path):
            continue

        img = cv2.imread(img_path)
        h, w, _ = img.shape

        with open(label_path) as f:
            lines = f.readlines()

        # pozitivni
        for line in lines:
            if pos_count >= MAX_POS:
                break

            x, y, bw, bh = yolo_to_bbox(line, w, h)

            patch = img[y:y+bh, x:x+bw]
            if patch.size == 0:
                continue

            patch = cv2.resize(patch, (PATCH_SIZE, PATCH_SIZE))
            cv2.imwrite(f"patches/positive/pos_{pos_count}.png", patch)
            pos_count += 1

        # negativni
     
        while neg_count < MAX_NEG:
            rx = random.randint(0, w - PATCH_SIZE)
            ry = random.randint(0, h - PATCH_SIZE)

            overlap = False
            for line in lines:
                x, y, bw, bh = yolo_to_bbox(line, w, h)
                if rx < x+bw and rx+PATCH_SIZE > x and ry < y+bh and ry+PATCH_SIZE > y:
                    overlap = True
                    break

            if overlap:
                continue

            patch = img[ry:ry+PATCH_SIZE, rx:rx+PATCH_SIZE]
            cv2.imwrite(f"patches/negative/neg_{neg_count}.png", patch)
            neg_count += 1

        if pos_count >= MAX_POS and neg_count >= MAX_NEG:
            break

    if pos_count >= MAX_POS and neg_count >= MAX_NEG:
        break


print("GOTOVO!")
print(f"Pozitivni patchevi: {pos_count}")
print(f"Negativni patchevi: {neg_count}")
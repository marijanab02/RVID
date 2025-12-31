import os
import cv2

DATASET_FOLDERS = [
    "PV01/PV01_Rooftop_Brick",
    "PV01/PV01_Rooftop_FlatConcrete",
    "PV01/PV01_Rooftop_SteelTile"
]

SMALL_BOX_THRESHOLD = 0.002   # premali box (normalizirana površina)
LARGE_BOX_THRESHOLD = 0.8     # preveliki box


print("\n ANALIZA PROBLEMA U DATASETU\n")

for folder in DATASET_FOLDERS:
    print(f"\nFolder: {folder}")

    files = os.listdir(folder)

    images = [f for f in files if f.endswith(".bmp") and not f.endswith("_label.bmp")]
    labels = [f for f in files if f.endswith(".txt")]

    image_names = set(f.replace(".bmp", "") for f in images)
    label_names = set(f.replace(".txt", "") for f in labels)

    # slika bez anotacije
    no_label = image_names - label_names
    for name in no_label:
        print(f"Slika bez anotacije: {name}.bmp")

    # anotacija bez slike
    no_image = label_names - image_names
    for name in no_image:
        print(f"Anotacija bez slike: {name}.txt")

    # provjera bounding boxova
    for txt_file in labels:
        txt_path = os.path.join(folder, txt_file)
        img_path = txt_path.replace(".txt", ".bmp")

        if not os.path.exists(img_path):
            continue

        img = cv2.imread(img_path)
        h, w, _ = img.shape

        with open(txt_path, "r") as f:
            for line_num, line in enumerate(f, start=1):
                parts = line.strip().split()
                if len(parts) != 5:
                    continue

                class_id, xc, yc, bw, bh = map(float, parts)

                # bounding box izvan granica
                if not (0 <= xc <= 1 and 0 <= yc <= 1 and 0 < bw <= 1 and 0 < bh <= 1):
                    print(f"Bounding box izvan granica: {txt_file}, linija {line_num}")

                # premali ili preveliki box
                area = bw * bh
                if area < SMALL_BOX_THRESHOLD:
                    print(f"Premali bounding box: {txt_file}, linija {line_num}, area={area:.6f}")

                if area > LARGE_BOX_THRESHOLD:
                    print(f"Preveliki bounding box: {txt_file}, linija {line_num}, area={area:.2f}")

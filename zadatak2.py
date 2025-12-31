import cv2
import os

DATASET_FOLDERS = [
    "PV01/PV01_Rooftop_Brick",
    "PV01/PV01_Rooftop_FlatConcrete",
    "PV01/PV01_Rooftop_SteelTile"
]

CLASS_ID = 0  # solar panel
MIN_AREA = 50  # filtriranje šuma


def process_folder(folder_path):
    print(f"\nObrađujem folder: {folder_path}")

    for file in os.listdir(folder_path):

        # preskoči label datoteke
        if not file.endswith(".bmp") or file.endswith("_label.bmp"):
            continue

        image_path = os.path.join(folder_path, file)
        label_path = image_path.replace(".bmp", "_label.bmp")
        txt_path = image_path.replace(".bmp", ".txt")

        if not os.path.exists(label_path):
            print(f"Nema label za {file}")
            continue

        # učitaj sliku i masku
        img = cv2.imread(image_path)
        label = cv2.imread(label_path, cv2.IMREAD_GRAYSCALE)

        if img is None or label is None:
            print(f"Greška pri učitavanju {file}")
            continue

        h_img, w_img, _ = img.shape

        # binarizacija maske
        _, binary = cv2.threshold(label, 1, 255, cv2.THRESH_BINARY)

        # konture = objekti
        contours, _ = cv2.findContours(
            binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )

        yolo_lines = []

        for cnt in contours:
            x, y, w, h = cv2.boundingRect(cnt)

            if w * h < MIN_AREA:
                continue

            # YOLO normalizacija
            x_center = (x + w / 2) / w_img
            y_center = (y + h / 2) / h_img
            width = w / w_img
            height = h / h_img

            yolo_lines.append(
                f"{CLASS_ID} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}"
            )

        # spremi .txt
        with open(txt_path, "w") as f:
            for line in yolo_lines:
                f.write(line + "\n")

        print(f"{file} → {len(yolo_lines)} anotacija")


# --- POKRETANJE ---
for folder in DATASET_FOLDERS:
    process_folder(folder)

print("\nGotovo! Dataset je spreman za YOLO.")

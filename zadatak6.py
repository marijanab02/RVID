import os
import random
import shutil

# Izvorni folderi
SOURCE_FOLDERS = [
    "PV01/PV01_Rooftop_Brick",
    "PV01/PV01_Rooftop_FlatConcrete",
    "PV01/PV01_Rooftop_SteelTile"
]

# Odredišni folder
DEST = "dataset_yolo"

SPLIT = {
    "train": 0.7,
    "val": 0.2,
    "test": 0.1
}

# Kreiranje foldera
for split in SPLIT:
    os.makedirs(f"{DEST}/images/{split}", exist_ok=True)
    os.makedirs(f"{DEST}/labels/{split}", exist_ok=True)

# Skupljanje svih uzoraka
samples = []

for folder in SOURCE_FOLDERS:
    for file in os.listdir(folder):
        if file.endswith(".bmp") and not file.endswith("_label.bmp"):
            image_path = os.path.join(folder, file)
            label_path = image_path.replace(".bmp", ".txt")

            if os.path.exists(label_path):
                samples.append((image_path, label_path))

# Promiješaj uzorke
random.shuffle(samples)

# Broj uzoraka
total = len(samples)
train_end = int(total * SPLIT["train"])
val_end = train_end + int(total * SPLIT["val"])

train_samples = samples[:train_end]
val_samples = samples[train_end:val_end]
test_samples = samples[val_end:]

# Funkcija za kopiranje
def copy_samples(sample_list, split):
    for img_path, lbl_path in sample_list:
        shutil.copy(img_path, f"{DEST}/images/{split}")
        shutil.copy(lbl_path, f"{DEST}/labels/{split}")

copy_samples(train_samples, "train")
copy_samples(val_samples, "val")
copy_samples(test_samples, "test")

# ISPIS REZULTATA
print("PODJELA DATASETA")
print(f"Ukupno uzoraka: {total}")
print(f"Train: {len(train_samples)}")
print(f"Validation: {len(val_samples)}")
print(f"Test: {len(test_samples)}")

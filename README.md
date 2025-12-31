# Prepoznavanje pokrivenosti krovova solarnim panelima pomoću računalnog vida
#### Ivana Stojić, Maja Kovačić i Marijana Bandić

---

### ZADATAK 1: UČITAVANJE DATASETA I OSNOVNI PREGLED
Dataset sadrži tri klase krovova:
- **Brick**
- **Flat Concrete**
- **Steel Tile**

Primjer ispisa programa za Zadatak 1:

Visina slike: 256 px
Širina slike: 256 px
Broj kanala: 3

![Slika](images-README/zadatak1.png)

---

### ZADATAK 2: UČITAVANJE I PARSIRANJE ANOTACIJA 
YOLO anotacije se generiraju iz segmentacijskih maski.  
Zadatak 2 za svaku sliku, koristeći njenu `label.bmp`, generira `.txt` file ove strukture:

```python
<class_id> <x_center> <y_center> <width> <height>
```

- `class_id` – ID klase objekta (npr. 0 = solar panel)  
- `x_center` – x koordinata centra bounding boxa  
- `y_center` – y koordinata centra bounding boxa  
- `width` – širina bounding boxa  
- `height` – visina bounding boxa  

---

### ZADATAK 3: VIZUALIZACIJA ANOTACIJA 
Korištenjem ranije generiranih anotacija u zadatku 2 crta se bounding box za svaki solarni panel na slici.

![Primjer ispisa za zadatak3](images-README/zadatak3.png)

---

### ZADATAK 4: STATISTIKA DATASETA 

UKUPNO SLIKA: 645
UKUPNO ANOTIRANIH OBJEKATA: 5252

BROJ INSTANCI PO KLASI:
Brick roof: 211
Flat concrete roof: 4409
Steel tile roof: 632


![Broj solarnih panela po tipu krova](images-README/zadatak4.png)

---

### ZADATAK 5: PROVJERA KVALITETE PODATAKA
U zadatku 5 smo pokušali pronaći greške u datasetu poput:
- slika bez anotacija,
- anotacija bez slike,
- bounding box izvan granica slike,
- izrazito mali ili veliki bounding box.  

Svaka slika ima anotaciju, kao što svaka anotacija ima sliku, ali smo primijetili više slika koje imaju izrazito mali bounding box. Primjer slike s jednim solarnim panelom s malim bounding boxom

![Slika s jednim solarnim panelom s malim bounding boxom](images-README/zadatak5.png)

---

### ZADATAK 6: PODJELA DATASETA 
S obzirom da je struktura direktorija sa slikama ovakva:

```python
SOURCE_FOLDERS = [
    "PV01/PV01_Rooftop_Brick",
    "PV01/PV01_Rooftop_FlatConcrete",
    "PV01/PV01_Rooftop_SteelTile"
]
```
U zadatku 6 sve slike su podijeljene na Train/Validation/Test skupove 70/20/10, organizirano na sljedeći način:
```python
data/
├─ images/ 
│  ├─ train/ 
│  ├─ val/ 
│  └─ test/ 
└─ labels/ 
   ├─ train/ 
   ├─ val/ 
   └─ test/
```
U images direktoriju se nalaze sve slike, a u labels direktoriju su labeli za svaku sliku u .txt formatu.

### ZADATAK 7: REFLEKSIJA

Najveći problem dataseta je neuravnoteženost klasa, jer klasa Flat concrete roof ima znatno više instanci od ostalih. Zbog toga model može postati pristran i lošije učiti rjeđe klase. Najteža klasa za učenje je Brick roof, jer ima najmanji broj instanci i vizualno je slična klasi Steel tile roof. Dodatni problem predstavlja slabiji kontrast solarnih panela na takvim krovovima. Dataset bi se mogao poboljšati povećanjem broja slika za slabije zastupljene klase. Također, primjena data augmentationa i raznovrsnijih uvjeta snimanja mogla bi poboljšati rezultate modela.

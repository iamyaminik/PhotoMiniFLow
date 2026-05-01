import os
import shutil

# Change this to your shoot folder
BASE_PATH = "/Users/yaminikancharana/Desktop/Photography/PhotoMiniFLow"

SOURCE = os.path.join(BASE_PATH, "UNSORTED")
RAW = os.path.join(BASE_PATH, "RAW")
JPEG = os.path.join(BASE_PATH, "JPEG")
BACKUP = os.path.join(BASE_PATH, "BACKUP_RAW")

RAW_EXT = [".nef", ".cr2", ".arw"]
JPEG_EXT = [".jpg", ".jpeg"]

# create folders
for folder in [RAW, JPEG, BACKUP]:
    os.makedirs(folder, exist_ok=True)

if not os.path.isdir(SOURCE):
    raise FileNotFoundError(f"Source folder not found: {SOURCE}")

for file in os.listdir(SOURCE):
    path = os.path.join(SOURCE, file)

    if not os.path.isfile(path):
        continue

    ext = os.path.splitext(file)[1].lower()

    if ext in RAW_EXT:
        shutil.move(path, os.path.join(RAW, file))
        shutil.copy(os.path.join(RAW, file), os.path.join(BACKUP, file))

    elif ext in JPEG_EXT:
        shutil.move(path, os.path.join(JPEG, file))

print("Done organizing files.")

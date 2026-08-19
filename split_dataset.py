import os
import random
import shutil

# Set random seed
random.seed(42)

SOURCE_DIR = "CT-Kidney Dataset"
TARGET_DIR = "dataset"

CLASSES = ["Normal", "Tumor"]

TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

for cls in CLASSES:
    source_path = os.path.join(SOURCE_DIR, cls)

    images = [
        img for img in os.listdir(source_path)
        if img.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    random.shuffle(images)

    total = len(images)

    train_end = int(total * TRAIN_RATIO)
    val_end = train_end + int(total * VAL_RATIO)

    train_images = images[:train_end]
    val_images = images[train_end:val_end]
    test_images = images[val_end:]

    for folder in ["train", "validation", "test"]:
        os.makedirs(os.path.join(TARGET_DIR, folder, cls), exist_ok=True)

    for img in train_images:
        shutil.copy(
            os.path.join(source_path, img),
            os.path.join(TARGET_DIR, "train", cls, img)
        )

    for img in val_images:
        shutil.copy(
            os.path.join(source_path, img),
            os.path.join(TARGET_DIR, "validation", cls, img)
        )

    for img in test_images:
        shutil.copy(
            os.path.join(source_path, img),
            os.path.join(TARGET_DIR, "test", cls, img)
        )

print("✅ Dataset split completed successfully!")
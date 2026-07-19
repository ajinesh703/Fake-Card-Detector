# Run this once you've built a small dataset like:
#
#   ml/dataset/real/   -> ELA images generated from genuine, unedited card photos
#   ml/dataset/fake/   -> ELA images generated from cards you deliberately tampered
#                          with (copy-pasted digits, font swap, smudged hologram etc.)
#
# There's no public real-vs-fake credit card image dataset (privacy + PCI
# reasons), so this repo ships without one. The app works fine without this
# model trained at all - it just relies on ELA + metadata + OCR until you
# build a dataset and run this. 50-100 images per class is enough to get a
# usable demo going with transfer learning since MobileNetV2 is frozen.

import os
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from model_arch import build_model

HERE = os.path.dirname(__file__)
DATASET_DIR = os.path.join(HERE, "dataset")
SAVE_PATH = os.path.join(HERE, "saved_model", "forgery_model.h5")

datagen = ImageDataGenerator(rescale=1.0 / 255, validation_split=0.2)

train_gen = datagen.flow_from_directory(
    DATASET_DIR, target_size=(224, 224), batch_size=16, class_mode="binary", subset="training"
)
val_gen = datagen.flow_from_directory(
    DATASET_DIR, target_size=(224, 224), batch_size=16, class_mode="binary", subset="validation"
)

if __name__ == "__main__":
    model = build_model()
    model.fit(train_gen, validation_data=val_gen, epochs=15)
    model.save(SAVE_PATH)
    print(f"saved model to {SAVE_PATH}")

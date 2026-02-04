import os
import numpy as np
import cv2
import tensorflow as tf
from tensorflow.keras.layers import *
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

# --------------------
# Paths
# --------------------
IMG_HEIGHT = 256
IMG_WIDTH = 256

TRAIN_IMG_DIR = "data/segmentation/train/images"
TRAIN_MASK_DIR = "data/segmentation/train/masks"
VAL_IMG_DIR   = "data/segmentation/test/images"
VAL_MASK_DIR  = "data/segmentation/test/masks"

MODEL_PATH = "models/segmentation_unet.h5"

os.makedirs("models", exist_ok=True)

# --------------------
# Data Loader
# --------------------
def load_data(img_dir, mask_dir):
    images, masks = [], []

    # Hidden files ignore karne ke liye filtering
    img_files = sorted([f for f in os.listdir(img_dir) if not f.startswith('.')])
    mask_files = set(os.listdir(mask_dir))

    skipped = 0

    for img_name in img_files:
        base = os.path.splitext(img_name)[0]

        candidates = [
            img_name, base + "_mask.png", base + "_mask.jpg",
            base + ".png", base + ".jpg"
        ]

        mask_name = None
        for c in candidates:
            if c in mask_files:
                mask_name = c
                break

        if mask_name is None:
            skipped += 1
            continue

        img_path = os.path.join(img_dir, img_name)
        mask_path = os.path.join(mask_dir, mask_name)

        img = cv2.imread(img_path)
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)

        if img is None or mask is None:
            skipped += 1
            continue

        img = cv2.resize(img, (IMG_WIDTH, IMG_HEIGHT))
        img = img / 255.0

        mask = cv2.resize(mask, (IMG_WIDTH, IMG_HEIGHT))
        mask = np.where(mask > 127, 1.0, 0.0).astype(np.float32) 
        mask = np.expand_dims(mask, axis=-1)

        images.append(img)
        masks.append(mask)

    print(f"Loaded {len(images)} samples, skipped {skipped} mismatched files")
    return np.array(images), np.array(masks)

print("📥 Loading segmentation data...")
X_train, y_train = load_data(TRAIN_IMG_DIR, TRAIN_MASK_DIR)
X_val, y_val     = load_data(VAL_IMG_DIR, VAL_MASK_DIR)

print(f"Train samples: {len(X_train)}")
print(f"Validation samples: {len(X_val)}")

# --------------------
# Dice Loss
# --------------------
def dice_loss(y_true, y_pred):
    smooth = 1e-6
    y_true_f = tf.reshape(y_true, [-1])
    y_pred_f = tf.reshape(y_pred, [-1])
    intersection = tf.reduce_sum(y_true_f * y_pred_f)
    return 1 - (2. * intersection + smooth) / (
        tf.reduce_sum(y_true_f) + tf.reduce_sum(y_pred_f) + smooth
    )

# --------------------
# U-Net Model
# --------------------
def unet_model(input_size=(256, 256, 3)):
    inputs = Input(input_size)

    c1 = Conv2D(64, 3, activation='relu', padding='same')(inputs)
    c1 = Conv2D(64, 3, activation='relu', padding='same')(c1)
    p1 = MaxPooling2D()(c1)

    c2 = Conv2D(128, 3, activation='relu', padding='same')(p1)
    c2 = Conv2D(128, 3, activation='relu', padding='same')(c2)
    p2 = MaxPooling2D()(c2)

    c3 = Conv2D(256, 3, activation='relu', padding='same')(p2)
    c3 = Conv2D(256, 3, activation='relu', padding='same')(c3)
    p3 = MaxPooling2D()(c3)

    c4 = Conv2D(512, 3, activation='relu', padding='same')(p3)
    c4 = Conv2D(512, 3, activation='relu', padding='same')(c4)

    u5 = UpSampling2D()(c4)
    u5 = Concatenate()([u5, c3])
    c5 = Conv2D(256, 3, activation='relu', padding='same')(u5)
    c5 = Conv2D(256, 3, activation='relu', padding='same')(c5)

    u6 = UpSampling2D()(c5)
    u6 = Concatenate()([u6, c2])
    c6 = Conv2D(128, 3, activation='relu', padding='same')(u6)
    c6 = Conv2D(128, 3, activation='relu', padding='same')(c6)

    u7 = UpSampling2D()(c6)
    u7 = Concatenate()([u7, c1])
    c7 = Conv2D(64, 3, activation='relu', padding='same')(u7)
    c7 = Conv2D(64, 3, activation='relu', padding='same')(c7)

    outputs = Conv2D(1, 1, activation='sigmoid')(c7)

    model = Model(inputs, outputs)
    return model


model = unet_model()

model.compile(
    optimizer='adam',
    loss=dice_loss,
    metrics=[tf.keras.metrics.BinaryIoU(target_class_ids=[1], threshold=0.5, name='iou')]
)

callbacks = [
    ModelCheckpoint(MODEL_PATH, save_best_only=True, verbose=1, monitor='val_loss'), # Monitor Loss, not accuracy
    EarlyStopping(patience=5, restore_best_weights=True, monitor='val_loss')
]

print("🚀 Training U-Net segmentation model...")
model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=30,  # Thoda badha diya
    batch_size=8,
    callbacks=callbacks
)

print("✅ Segmentation model training complete!")
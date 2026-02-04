import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, BatchNormalization
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

# --------------------
# Paths & Params
# --------------------
IMG_SIZE = 224
BATCH_SIZE = 16
EPOCHS = 20

TRAIN_DIR = "data/classification/train"
VAL_DIR   = "data/classification/test"

MODEL_PATH = "models/classification_model.h5"
os.makedirs("models", exist_ok=True)

# --------------------
# Data Generators
# --------------------
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=15,       # Thoda range badhaya
    width_shift_range=0.1,
    height_shift_range=0.1,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

print("📦 Loading Data...")
train_gen = train_datagen.flow_from_directory(
    TRAIN_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical"
)

val_gen = val_datagen.flow_from_directory(
    VAL_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical"
)

NUM_CLASSES = train_gen.num_classes
print("Classes:", train_gen.class_indices)

# --------------------
# Model: EfficientNet (Fine-Tuning Setup)
# --------------------
base_model = EfficientNetB0(
    weights="imagenet",
    include_top=False,
    input_shape=(IMG_SIZE, IMG_SIZE, 3)
)

# 1. Base model ko trainable karo
base_model.trainable = True 

# ⚠️ CRITICAL TRICK FOR EFFICIENTNET:
# EfficientNet ki BatchNormalization layers ko freeze rakhna zaroori hai
# warna accuracy gir sakti hai (Internal statistics kharab ho jate hain)
for layer in base_model.layers:
    if isinstance(layer, BatchNormalization):
        layer.trainable = False

# Optimizer define kiya (Low Learning Rate for Fine-Tuning)
optimizer = tf.keras.optimizers.Adam(learning_rate=1e-5)

x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation="relu")(x)
x = Dropout(0.5)(x)
outputs = Dense(NUM_CLASSES, activation="softmax")(x)

model = Model(inputs=base_model.input, outputs=outputs)

model.compile(
    optimizer=optimizer,  
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# --------------------
# Callbacks
# --------------------
callbacks = [
    ModelCheckpoint(MODEL_PATH, save_best_only=True, verbose=1, monitor='val_accuracy'),
    EarlyStopping(patience=5, restore_best_weights=True, monitor='val_loss')
]

# --------------------
# Train
# --------------------
print("🚀 Training tumor classification model (Fine-Tuning Mode)...")
history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS,
    callbacks=callbacks
)

print("✅ Classification model training complete!")
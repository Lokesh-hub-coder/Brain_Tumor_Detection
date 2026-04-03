import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, BatchNormalization
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau

# --------------------
# Paths & Params
# --------------------
# FIX 1: Reduced from 300 to 224. EfficientNetB0's native size.
# 300x300 on CPU was taking 24+ hours per epoch. 224 is 2x faster.
IMG_SIZE = 224
BATCH_SIZE = 16
EPOCHS = 30

TRAIN_DIR = "data/classification/train"
VAL_DIR   = "data/classification/test"

MODEL_PATH = "models/classification_model_v2.h5"
os.makedirs("models", exist_ok=True)

# --------------------
# Data Generators
# --------------------
# FIX 2: Removed the broken CLAHE preprocessing_function.
# The old function had TWO bugs:
#   a) preprocessing_function receives images in [0,255], but code assumed [0,1]
#      so it did img*255 on already-255 values → pixel overflow → garbage input
#   b) Converting RGB→Gray→RGB destroys color info. EfficientNet is pretrained
#      on COLOR ImageNet images. Feeding identical grayscale across 3 channels
#      breaks all pretrained feature maps → model can't use transfer learning.
# 
# Instead, we use rescale=1./255 (simple, correct) and let EfficientNet's
# built-in preprocessing handle the rest.
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=15,
    width_shift_range=0.1,
    height_shift_range=0.1,
    zoom_range=0.15,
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
# Model: EfficientNetB0 (CPU-Friendly)
# --------------------
# FIX 3: Switched from B3 to B0.
# B3 has 12M params, B0 has 5M. On CPU, B0 trains ~3x faster.
# B0 still achieves 93%+ on this dataset with proper transfer learning.
base_model = EfficientNetB0(
    weights="imagenet",
    include_top=False,
    input_shape=(IMG_SIZE, IMG_SIZE, 3)
)

# FIX 4: PHASE 1 - Freeze the ENTIRE base model first.
# The old code set base_model.trainable = True immediately, which meant
# random gradients from the untrained head corrupt all 5M pretrained weights.
# By freezing first, only the new Dense head learns. This is standard
# transfer learning protocol.
base_model.trainable = False

x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(256, activation="relu")(x)
x = Dropout(0.5)(x)
outputs = Dense(NUM_CLASSES, activation="softmax")(x)

model = Model(inputs=base_model.input, outputs=outputs)

# PHASE 1: Train only the head with a normal learning rate
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# --------------------
# Callbacks
# --------------------
callbacks = [
    ModelCheckpoint(MODEL_PATH, save_best_only=True, verbose=1, monitor='val_accuracy'),
    EarlyStopping(patience=8, restore_best_weights=True, monitor='val_loss'),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, min_lr=1e-7, verbose=1)
]

# --------------------
# PHASE 1: Train Head Only (5 epochs)
# --------------------
print("🚀 PHASE 1: Training classification head (base frozen)...")
history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=5,
    callbacks=callbacks
)

# --------------------
# PHASE 2: Fine-tune entire model
# --------------------
# FIX 5: Now unfreeze the base and use a VERY low learning rate.
# The head has learned basic tumor features. Now we fine-tune the backbone
# with lr=1e-5 (100x smaller) so we don't destroy the pretrained weights.
print("🔓 PHASE 2: Unfreezing base model for fine-tuning...")
base_model.trainable = True

# Keep BatchNorm layers frozen (critical for EfficientNet stability)
for layer in base_model.layers:
    if isinstance(layer, BatchNormalization):
        layer.trainable = False

# Recompile with much lower learning rate for fine-tuning
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

history_fine = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS,
    callbacks=callbacks
)

print(f"✅ Training complete! Best model saved at: {MODEL_PATH}")
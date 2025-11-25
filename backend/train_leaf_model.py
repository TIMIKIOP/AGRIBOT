import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras import layers, models
import os, json

# Paths
BASE_DIR = os.path.join(os.path.dirname(__file__), "..")  # goes one folder up
DATA_DIR = os.path.join(BASE_DIR, "data")
TRAIN_DIR = os.path.join(DATA_DIR, "train")
VAL_DIR = os.path.join(DATA_DIR, "val")
OUT_DIR = os.path.join(os.path.dirname(__file__), "models")

os.makedirs(OUT_DIR, exist_ok=True)

IMG_SIZE = (224, 224)
BATCH = 16
EPOCHS = 8

# Data generators
train_gen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True
).flow_from_directory(TRAIN_DIR, target_size=IMG_SIZE, batch_size=BATCH, class_mode="categorical")

val_gen = ImageDataGenerator(rescale=1./255).flow_from_directory(VAL_DIR, target_size=IMG_SIZE, batch_size=BATCH, class_mode="categorical")

# Save label map
labels = {v: k for k, v in train_gen.class_indices.items()}
with open(os.path.join(OUT_DIR, "labels.json"), "w") as f:
    json.dump(labels, f)
print("✅ Labels saved:", labels)

# Build model (MobileNetV2)
base = tf.keras.applications.MobileNetV2(weights="imagenet", include_top=False, input_shape=(*IMG_SIZE,3))
x = layers.GlobalAveragePooling2D()(base.output)
x = layers.Dropout(0.3)(x)
out = layers.Dense(len(train_gen.class_indices), activation="softmax")(x)
model = models.Model(inputs=base.input, outputs=out)

# Freeze base
for layer in base.layers:
    layer.trainable = False

model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
model.summary()

# Train
history = model.fit(train_gen, validation_data=val_gen, epochs=EPOCHS)
model.save(os.path.join(OUT_DIR, "mobilenet_leaf_model.h5"))
print("✅ Model saved at:", os.path.join(OUT_DIR, "mobilenet_leaf_model.h5"))

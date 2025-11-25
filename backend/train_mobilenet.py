# train_mobilenet.py
import os
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from train_utils import set_seed, make_generators, evaluate_model

set_seed(42)

BASE = os.path.dirname(__file__)
TRAIN_DIR = os.path.join(BASE, "data", "train")
VAL_DIR = os.path.join(BASE, "data", "val")
IMG_SIZE = (224,224)
BATCH = 32
EPOCHS = 20
MODEL_OUT = os.path.join(BASE, "models", "mobilenet_leaf_model.h5")

train_gen, val_gen = make_generators(TRAIN_DIR, VAL_DIR, IMG_SIZE, BATCH)
num_classes = train_gen.num_classes

# build model
base = MobileNetV2(weights='imagenet', include_top=False, input_shape=(IMG_SIZE[0],IMG_SIZE[1],3))
base.trainable = False  # start with frozen base

x = base.output
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.3)(x)
x = layers.Dense(256, activation='relu')(x)
x = layers.Dropout(0.2)(x)
out = layers.Dense(num_classes, activation='softmax')(x)

model = models.Model(inputs=base.input, outputs=out)
model.compile(optimizer=optimizers.Adam(1e-3), loss='categorical_crossentropy', metrics=['accuracy'])

callbacks = [
    ModelCheckpoint(MODEL_OUT, monitor='val_accuracy', save_best_only=True, verbose=1),
    EarlyStopping(monitor='val_accuracy', patience=6, restore_best_weights=True, verbose=1),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, verbose=1)
]

history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=EPOCHS,
    callbacks=callbacks
)

# Optional: fine-tune a few layers
base.trainable = True
for layer in base.layers[:-30]:
    layer.trainable = False

model.compile(optimizer=optimizers.Adam(1e-4), loss='categorical_crossentropy', metrics=['accuracy'])
fine_history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=10,
    callbacks=callbacks
)

# Evaluate and print
evaluate_model(model, val_gen, train_gen.class_indices, out_path=os.path.join(BASE, "mobilenet_report.txt"))
print("Saved:", MODEL_OUT)

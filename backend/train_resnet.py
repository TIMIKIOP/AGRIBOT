# train_resnet.py
import os
from tensorflow.keras.applications import ResNet50V2
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from train_utils import set_seed, make_generators, evaluate_model

def train_resnet():
    print("✅ ResNet50V2 training started...\n")

    # Set random seed for reproducibility
    set_seed(42)

    # Directories
    BASE = os.path.dirname(__file__)
    TRAIN_DIR = os.path.join(BASE, "data", "train")
    VAL_DIR = os.path.join(BASE, "data", "val")
    IMG_SIZE = (224, 224)
    BATCH = 24
    EPOCHS = 20
    MODEL_OUT = os.path.join(BASE, "models", "resnet_leaf_model.h5")

    print(f"📂 Training directory: {TRAIN_DIR}")
    print(f"📂 Validation directory: {VAL_DIR}")

    # Make sure folders exist
    if not os.path.exists(TRAIN_DIR) or not os.path.exists(VAL_DIR):
        print("❌ Error: Training/Validation folders not found!")
        return

    # Data Generators
    train_gen, val_gen = make_generators(TRAIN_DIR, VAL_DIR, IMG_SIZE, BATCH)
    num_classes = train_gen.num_classes
    print(f"🧩 Classes detected: {train_gen.class_indices}")

    # Base Model
    base = ResNet50V2(weights='imagenet', include_top=False, input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3))
    base.trainable = False

    # Custom Head
    x = base.output
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.35)(x)
    x = layers.Dense(256, activation='relu')(x)
    x = layers.Dropout(0.25)(x)
    out = layers.Dense(num_classes, activation='softmax')(x)

    model = models.Model(inputs=base.input, outputs=out)
    model.compile(optimizer=optimizers.Adam(1e-3), loss='categorical_crossentropy', metrics=['accuracy'])

    callbacks = [
        ModelCheckpoint(MODEL_OUT, monitor='val_accuracy', save_best_only=True, verbose=1),
        EarlyStopping(monitor='val_accuracy', patience=6, restore_best_weights=True, verbose=1),
        ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, verbose=1)
    ]

    # === Initial training ===
    print("\n🚀 Starting initial training (frozen base)...\n")
    history = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS,
        callbacks=callbacks
    )

    # === Fine-tuning ===
    print("\n🔧 Fine-tuning ResNet layers...\n")
    base.trainable = True
    for layer in base.layers[:-40]:
        layer.trainable = False

    model.compile(optimizer=optimizers.Adam(1e-4), loss='categorical_crossentropy', metrics=['accuracy'])
    fine_history = model.fit(train_gen, validation_data=val_gen, epochs=8, callbacks=callbacks)

    # === Evaluation ===
    print("\n📊 Evaluating model performance...\n")
    evaluate_model(model, val_gen, train_gen.class_indices, out_path=os.path.join(BASE, "resnet_report.txt"))
    print(f"\n✅ Training complete. Model saved at: {MODEL_OUT}")

# === Entry Point ===
if __name__ == "__main__":
    train_resnet()

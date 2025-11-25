# train_utils.py
import os, random, numpy as np, tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix

def set_seed(seed=42):
    os.environ['PYTHONHASHSEED'] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    tf.random.set_seed(seed)

def make_generators(train_dir, val_dir, img_size=(224,224), batch_size=32):
    # Same preprocessing for both models
    train_gen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.12,
        height_shift_range=0.12,
        shear_range=0.08,
        zoom_range=0.12,
        horizontal_flip=True,
        fill_mode='reflect'
    ).flow_from_directory(
        train_dir, target_size=img_size, batch_size=batch_size, class_mode='categorical'
    )

    val_gen = ImageDataGenerator(rescale=1./255).flow_from_directory(
        val_dir, target_size=img_size, batch_size=batch_size, class_mode='categorical', shuffle=False
    )

    return train_gen, val_gen

def evaluate_model(model, generator, class_indices, out_path=None):
    # predict on generator (no shuffle)
    import numpy as np
    preds = model.predict(generator, verbose=1)
    y_true = generator.classes
    y_pred = np.argmax(preds, axis=1)
    labels = {v:k for k,v in class_indices.items()}
    y_true_names = [labels[i] for i in y_true]
    y_pred_names = [labels[i] for i in y_pred]
    report = classification_report(y_true_names, y_pred_names, output_dict=False)
    cm = confusion_matrix(y_true, y_pred)
    print("Classification Report:\n", report)
    print("Confusion Matrix:\n", cm)
    if out_path:
        with open(out_path, "w") as f:
            f.write("Classification Report\n")
            f.write(report + "\n\n")
            f.write("Confusion Matrix\n")
            np.savetxt(f, cm, fmt='%d')
    return report, cm

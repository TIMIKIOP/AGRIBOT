# evaluate_both.py
import os, json, numpy as np
import tensorflow as tf
from train_utils import make_generators, evaluate_model

BASE = os.path.dirname(__file__)
TEST_DIR = os.path.join(BASE, "data", "test")
VAL_DIR = os.path.join(BASE, "data", "val")
TRAIN_DIR = os.path.join(BASE, "data", "train")

# generators for class_indices
train_gen, val_gen = make_generators(TRAIN_DIR, VAL_DIR, img_size=(224,224), batch_size=32)
class_indices = train_gen.class_indices

mobilenet = tf.keras.models.load_model(os.path.join(BASE, "models", "mobilenet_leaf_model.h5"))
resnet = tf.keras.models.load_model(os.path.join(BASE, "models", "resnet_leaf_model.h5"))

# create test generator
from tensorflow.keras.preprocessing.image import ImageDataGenerator
test_gen = ImageDataGenerator(rescale=1./255).flow_from_directory(TEST_DIR, target_size=(224,224), batch_size=32, class_mode='categorical', shuffle=False)

print("== MobileNet evaluation ==")
evaluate_model(mobilenet, test_gen, class_indices, out_path=os.path.join(BASE,"mobilenet_test_report.txt"))
print("== ResNet evaluation ==")
evaluate_model(resnet, test_gen, class_indices, out_path=os.path.join(BASE,"resnet_test_report.txt"))

# produce a simple metrics comparison
p1 = mobilenet.predict(test_gen)
p2 = resnet.predict(test_gen)
y_true = test_gen.classes
y1 = p1.argmax(axis=1)
y2 = p2.argmax(axis=1)
acc1 = (y1 == y_true).mean()
acc2 = (y2 == y_true).mean()
print("MobileNet test acc:", acc1)
print("ResNet test acc:", acc2)
with open(os.path.join(BASE, "comparison.txt"), "w") as f:
    f.write(f"mobilenet_acc:{acc1}\nresnet_acc:{acc2}\n")

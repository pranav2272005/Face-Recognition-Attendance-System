import os
import time
import cv2
import numpy as np
from PIL import Image
from threading import Thread
from config import CONFIG



# -------------- image labesl ------------------------

def getImagesAndLabels(path):
    # get the path of all the files in the folder
    if not os.path.isdir(path):
        raise FileNotFoundError(f"Training images folder not found: {path}")

    imagePaths = [
        os.path.join(path, f)
        for f in os.listdir(path)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp"))
    ]
    # print(imagePaths)

    # create empth face list
    faces = []
    # create empty ID list
    Ids = []
    # now looping through all the image paths and loading the Ids and the images
    for imagePath in imagePaths:
        # loading the image and converting it to gray scale
        pilImage = Image.open(imagePath).convert("L")
        # Now we are converting the PIL image into numpy array
        imageNp = np.array(pilImage, "uint8")
        # getting the Id from the image
        parts = os.path.split(imagePath)[-1].split(".")
        if len(parts) < 3:
            # expected format: Name.<Id>.<sample>.jpg
            continue
        try:
            Id = int(parts[1])
        except ValueError:
            continue
        # extract the face from the training image sample
        faces.append(imageNp)
        Ids.append(Id)
    return faces, Ids


# ----------- train images function ---------------
def TrainImages():
    # OpenCV exposes LBPH under cv2.face.* (opencv-contrib).
    if hasattr(cv2, "face") and hasattr(cv2.face, "LBPHFaceRecognizer_create"):
        recognizer = cv2.face.LBPHFaceRecognizer_create()
    elif hasattr(cv2, "face") and hasattr(cv2.face, "LBPHFaceRecognizer"):
        recognizer = cv2.face.LBPHFaceRecognizer.create()
    else:
        raise RuntimeError(
            "LBPHFaceRecognizer is unavailable. Install opencv-contrib-python."
        )

    os.makedirs(CONFIG.training_images_dir, exist_ok=True)
    os.makedirs(CONFIG.models_dir, exist_ok=True)

    faces, ids = getImagesAndLabels(CONFIG.training_images_dir)
    if not faces:
        raise RuntimeError(f"No valid training images found in {CONFIG.training_images_dir}/")

    # Optional: show a counter while training
    counter_thread = Thread(
        target=counter_img, args=(CONFIG.training_images_dir,), daemon=True
    )
    counter_thread.start()

    recognizer.train(faces, np.array(ids))

    recognizer.save(CONFIG.training_model_path)
    print(f"Trained {len(faces)} images.")

# Optional, adds a counter for images trained (You can remove it)
def counter_img(path):
    imgcounter = 1
    imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
    for imagePath in imagePaths:
        print(str(imgcounter) + " Images Trained", end="\r")
        time.sleep(0.008)
        imgcounter += 1


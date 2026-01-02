import base64
import cv2
import numpy as np
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("DB_NAME")]
collection = db[os.getenv("COLLECTION_NAME")]

def load_faces_from_db():
    known_faces = []

    for doc in collection.find():
        img_bytes = base64.b64decode(doc["image"])
        np_img = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(np_img, cv2.IMREAD_GRAYSCALE)

        known_faces.append({
            "name": doc["name"],
            "image": img
        })

    return known_faces

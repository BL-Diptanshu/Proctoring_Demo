import os
import cv2
import numpy as np
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

IMAGES_DIR = "images"

def image_to_bytes(image_path):
    with open(image_path, "rb") as f:
        return f.read()

def insert_faces():
    for person_name in os.listdir(IMAGES_DIR):
        person_path = os.path.join(IMAGES_DIR, person_name)

        if not os.path.isdir(person_path):
            continue

        for img_name in os.listdir(person_path):
            img_path = os.path.join(person_path, img_name)

            image_bytes = image_to_bytes(img_path)

            doc = {
                "name": person_name,
                "filename": img_name,
                "image": image_bytes
            }

            collection.insert_one(doc)
            print(f"Inserted: {person_name}/{img_name}")

if __name__ == "__main__":
    insert_faces()
import os
import cv2
import numpy as np
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

IMAGES_DIR = "images"

def image_to_bytes(image_path):
    with open(image_path, "rb") as f:
        return f.read()

def insert_faces():
    for person_name in os.listdir(IMAGES_DIR):
        person_path = os.path.join(IMAGES_DIR, person_name)

        if not os.path.isdir(person_path):
            continue

        for img_name in os.listdir(person_path):
            img_path = os.path.join(person_path, img_name)

            image_bytes = image_to_bytes(img_path)

            doc = {
                "name": person_name,
                "filename": img_name,
                "image": image_bytes
            }

            collection.insert_one(doc)
            print(f"Inserted: {person_name}/{img_name}")

if __name__ == "__main__":
    insert_faces()

import time
import cloudinary
import cloudinary.uploader
import cloudinary.api
import os
from dotenv import load_dotenv

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET"),
    secure=True
)

def generate_signature(folder: str = "uploads"):
    timestamp = int(time.time())

    if not folder.replace('-', '').replace('_', '').replace('/', '').isalnum():
        raise ValueError("Invalid folder name")

    signature = cloudinary.utils.api_sign_request(
        {"timestamp": timestamp, "folder": folder},
        os.getenv("CLOUDINARY_API_SECRET")
    )

    return {
        "signature": signature,
        "timestamp": timestamp,
        "folder": folder,
        "apiKey": os.getenv("CLOUDINARY_API_KEY"),
        "cloudName": os.getenv("CLOUDINARY_CLOUD_NAME")
    }

def upload_image(file, folder="uploads"):
    response = cloudinary.uploader.upload(file.file, folder=folder)
    return {
        "url": response["secure_url"],
        "public_id": response["public_id"],
        "resource_type": response["resource_type"],
    }

def get_image_info(public_id):
    return cloudinary.api.resource(public_id)


def delete_image(public_id: str):
    result = cloudinary.uploader.destroy(public_id)
    return result

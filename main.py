from fastapi import FastAPI, UploadFile, Form, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from cloudinary_signature import generate_signature, upload_image, get_image_info, delete_image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SignatureRequest(BaseModel):
    folder: str = "uploads"

class GetImageRequest(BaseModel):
    public_id: str
    
class DeleteImageRequest(BaseModel):
    public_id: str

@app.post("/cloudinary-signature")
async def get_signature(data: SignatureRequest):
    try:
        return generate_signature(data.folder)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/upload-image")
async def upload(file: UploadFile = File(...), folder: str = Form("uploads")):
    try:
        return upload_image(file, folder)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/get-image")
async def get_image(data: GetImageRequest):
    try:
        return get_image_info(data.public_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail="Image not found")


@app.delete("/delete-image")
async def delete_image_route(data: DeleteImageRequest):
    try:
        result = delete_image(data.public_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
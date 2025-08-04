# FastAPI Cloudinary Secure Upload

A FastAPI backend for securely handling image uploads to [Cloudinary](https://cloudinary.com/).  
Supports:
- 🔐 Signed upload signature generation
- 📤 Direct server-side file uploads
- 🔍 Retrieving image metadata by `public_id`

Secrets are stored in environment variables — keeping your API key and secret safe.

---

## 📂 Features

- ✅ `/cloudinary-signature`: Generate signed upload parameters for frontend
- ✅ `/upload-image`: Upload images via server (useful for internal tools)
- ✅ `/get-image`: Fetch Cloudinary metadata using `public_id`
- 🔒 Secure `.env` handling using `dotenv`
- 🛡 Input validation and CORS enabled

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/fastapi-cloudinary-secure-upload.git
cd fastapi-cloudinary-secure-upload
```

### 2. Install dependecies

```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
python -m uvicorn main:app --reload
```

### to test the api go to
```bash 
http://127.0.0.1:8000/docs
```
Steps. 
1. Exetute the cloudinary signature endpoint
2. Select and upload image in upload-image endpoint
   - Notice that when you upload an image, a public id is also returned. 
3. use the public id and try the get-image endpoint
   - you can use the secure_url and paste in any web browser url to see the image you have just uploaded. 
4. use the public id to delete image in delete-image endpoint


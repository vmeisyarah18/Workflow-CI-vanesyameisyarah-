# MLProject/upload_to_gdrive.py
import os
import json
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# 1. Load service account credentials
creds = json.loads(os.environ["GDRIVE_CREDENTIALS"])
credentials = Credentials.from_service_account_info(
    creds,
    scopes=["https://www.googleapis.com/auth/drive"]
)

# 2. Build Drive API
service = build('drive', 'v3', credentials=credentials)

# 3. ID Shared Drive / folder target
SHARED_DRIVE_ID = os.environ["GDRIVE_FOLDER_ID"]

def upload_directory(local_dir_path, parent_drive_id):
    """
    Upload folder/file secara rekursif ke Google Drive.
    """
    for item_name in os.listdir(local_dir_path):
        item_path = os.path.join(local_dir_path, item_name)
        if os.path.isdir(item_path):
            folder_meta = {
                'name': item_name,
                'mimeType': 'application/vnd.google-apps.folder',
                'parents': [parent_drive_id]
            }
            created_folder = service.files().create(
                body=folder_meta,
                fields='id',
                supportsAllDrives=True
            ).execute()
            new_folder_id = created_folder["id"]
            print(f"Created folder: {item_name} (ID: {new_folder_id})")
            upload_directory(item_path, new_folder_id)
        else:
            print(f"Uploading file: {item_name}")
            file_meta = {'name': item_name, 'parents': [parent_drive_id]}
            media = MediaFileUpload(item_path, resumable=True)
            service.files().create(
                body=file_meta,
                media_body=media,
                fields='id',
                supportsAllDrives=True
            ).execute()

# 4. Upload model/ folder saja (bukan seluruh mlruns)
local_model_path = "MLProject/model"
if os.path.exists(local_model_path):
    print(f"Uploading folder {local_model_path} to Shared Drive ID {SHARED_DRIVE_ID}")
    upload_directory(local_model_path, SHARED_DRIVE_ID)
else:
    print(f"Folder {local_model_path} not found, skipping upload.")

print("=== Upload to Google Drive completed! ===")

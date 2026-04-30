from bson import ObjectId
from config.db import db_client
from models.FolderRequest import GetFoldersList
from services.FolderService import create_folder, edit_folder, delete_folder, get_folders
from fastapi import HTTPException

async def handle_create_folder(folder_name: str) -> str:
    try:
        return await create_folder(folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

async def handle_edit_folder(old_folder_name: str, new_folder_name: str) -> str:
    try:
        collection = db_client.get_db_client().leads["folders"]
        folder = await collection.find_one({"folder_name": old_folder_name})
        if not folder:
            raise HTTPException(status_code=404, detail="Folder not found.")
        folder_id = str(folder["_id"])
        return await edit_folder(folder_id, new_folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")    

async def handle_delete_folder(folder_id: str) -> str:
    try:
        return await delete_folder(folder_id)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

async def handle_get_folders() -> GetFoldersList:
    try:
        return await get_folders()
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")    

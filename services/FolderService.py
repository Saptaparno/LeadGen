from config.db import db_client 
from fastapi import HTTPException
from bson import ObjectId


from models.FolderRequest import GetFolder, GetFoldersList

async def create_folder(folder_name: str) -> str:
    try:
        db = db_client.get_db_client().leads
        collection = db["folders"]
        await collection.update_one(
            {"folder_name": folder_name},
            {"$setOnInsert": {"folder_name": folder_name}},
            upsert=True,
        )
        return f"Folder '{folder_name}' created successfully."
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
    
async def edit_folder(folder_id: str, new_folder_name: str) -> str:
    try:
        db = db_client.get_db_client().leads
        collection = db["folders"]
        result = await collection.update_one(
            {"_id": ObjectId(folder_id)},
            {"$set": {"folder_name": new_folder_name}}
        )
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Folder not found.")
        return f"Folder renamed to '{new_folder_name}' successfully."
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

async def delete_folder(folder_id: str) -> str:
    try:
        db = db_client.get_db_client().leads
        collection = db["folders"]
        result = await collection.delete_one({"_id": ObjectId(folder_id)})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Folder not found.")
        return "Folder deleted successfully."
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
    
async def get_folders() -> GetFoldersList:
    try:
        db = db_client.get_db_client().leads
        collection = db["folders"]
        folders = await collection.find().to_list(length=None)
        return GetFoldersList(folders=[GetFolder(folder_name=folder["folder_name"], folder_id=str(folder["_id"])) for folder in folders])
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")    
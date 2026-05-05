from config.db import db_client
from models.FolderRequest import GetFoldersList
from models.GetLeads import GetLeads
from services.FolderService import (
    assign_leads_to_folder,
    create_folder,
    delete_folder,
    edit_folder,
    get_folders,
    get_leads_by_folder,
)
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


async def handle_assign_leads_to_folder(lead_ids: list[str], folder_id: str) -> str:
    try:
        return await assign_leads_to_folder(lead_ids, folder_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")


async def handle_get_folder_leads(folder_id: str) -> list[GetLeads]:
    try:
        return await get_leads_by_folder(folder_id)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

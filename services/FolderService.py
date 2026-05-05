from config.db import db_client 
from fastapi import HTTPException
from bson import ObjectId


from models.FolderRequest import GetFolder, GetFoldersList
from models.GetLeads import GetLeads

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


async def assign_leads_to_folder(lead_ids: list[str], folder_id: str) -> str:
    try:
        db = db_client.get_db_client().leads
        folders_collection = db["folders"]
        leads_collection = db["generated_leads"]

        folder = await folders_collection.find_one({"_id": ObjectId(folder_id)})
        if not folder:
            raise HTTPException(status_code=404, detail="Folder not found.")

        try:
            object_ids = [ObjectId(lid) for lid in lead_ids]
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid lead_id in list.")

        result = await leads_collection.update_many(
            {"_id": {"$in": object_ids}},
            {"$set": {"folder_id": folder_id}},
        )
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="No matching leads found.")

        msg = f"{result.matched_count} lead(s) assigned to folder successfully."
        if result.matched_count < len(lead_ids):
            msg += f" ({len(lead_ids) - result.matched_count} id(s) did not match any lead.)"
        return msg
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")


async def get_leads_by_folder(folder_id: str) -> list[GetLeads]:
    try:
        db = db_client.get_db_client().leads
        folders_collection = db["folders"]
        leads_collection = db["generated_leads"]

        folder = await folders_collection.find_one({"_id": ObjectId(folder_id)})
        if not folder:
            raise HTTPException(status_code=404, detail="Folder not found.")

        leads: list[GetLeads] = []
        cursor = leads_collection.find({"folder_id": folder_id})
        async for lead in cursor:
            leads.append(
                GetLeads(
                    lead_id=str(lead.get("_id")) if lead.get("_id") is not None else None,
                    name=lead.get("name", ""),
                    phone_number=lead.get("phone_number", ""),
                    address=lead.get("address", ""),
                    website=lead.get("website", ""),
                    rating=lead.get("rating", 0),
                    folder_id=str(lead.get("folder_id")) if lead.get("folder_id") is not None else None,
                )
            )
        return leads
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
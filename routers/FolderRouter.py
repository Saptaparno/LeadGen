from models.FolderRequest import CreateFolder, EditFolder
from models.LeadFolderRequest import AssignLeadsToFolderRequest
from middleware.auth import get_current_user
from controllers.FolderController import (
    handle_assign_leads_to_folder,
    handle_create_folder,
    handle_delete_folder,
    handle_edit_folder,
    handle_get_folder_leads,
    handle_get_folders,
)
from fastapi import APIRouter, Depends, HTTPException

get_all_folders_router = APIRouter()
create_folder_router = APIRouter()
edit_folder_router = APIRouter()
delete_folder_router = APIRouter()
folder_leads_router = APIRouter()
assign_lead_router = APIRouter()

@create_folder_router.post("/create-folder")
async def create_new_folder(
    folder_request: CreateFolder,
    current_user: str = Depends(get_current_user),
):
    try:
        return await handle_create_folder(folder_request.folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

@edit_folder_router.put("/edit-folder")
async def edit_existing_folder(
    folder_request: EditFolder,
    current_user: str = Depends(get_current_user),
):
    try:
        return await handle_edit_folder(folder_request.old_folder_name, folder_request.new_folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")       

@delete_folder_router.delete("/delete-folder/{folder_id}")
async def delete_existing_folder(
    folder_id: str,
    current_user: str = Depends(get_current_user),
):
    try:
        return await handle_delete_folder(folder_id)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
    
@get_all_folders_router.get("/folders")
async def get_all_folders(current_user: str = Depends(get_current_user)):
    try:
        return await handle_get_folders()
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")


@folder_leads_router.get("/folders/{folder_id}/leads")
async def get_leads_for_folder(
    folder_id: str,
    current_user: str = Depends(get_current_user),
):
    try:
        return await handle_get_folder_leads(folder_id)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")


@assign_lead_router.put("/folders/assign-leads")
async def assign_leads(
    payload: AssignLeadsToFolderRequest,
    current_user: str = Depends(get_current_user),
):
    try:
        return await handle_assign_leads_to_folder(payload.lead_ids, payload.folder_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

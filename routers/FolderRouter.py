from models.FolderRequest import CreateFolder, EditFolder
from controllers.FolderController import handle_create_folder , handle_edit_folder, handle_delete_folder, handle_get_folders
from fastapi import HTTPException, APIRouter

get_all_folders_router = APIRouter()
create_folder_router = APIRouter()
edit_folder_router = APIRouter()
delete_folder_router = APIRouter()

@create_folder_router.post("/create-folder")
async def create_new_folder(folder_request: CreateFolder):
    try:
        return await handle_create_folder(folder_request.folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")

@edit_folder_router.put("/edit-folder")
async def edit_existing_folder(folder_request: EditFolder):
    try:
        return await handle_edit_folder(folder_request.old_folder_name, folder_request.new_folder_name)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")       

@delete_folder_router.delete("/delete-folder/{folder_id}")
async def delete_existing_folder(folder_id: str):
    try:
        return await handle_delete_folder(folder_id)
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
    
@get_all_folders_router.get("/folders")
async def get_all_folders():
    try:
        return await handle_get_folders()
    except Exception as e:
        raise HTTPException(status_code=403, detail=f"Error occurred: {e}")
    
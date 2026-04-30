from pydantic import BaseModel

class CreateFolder(BaseModel):
    folder_name: str

class EditFolder(BaseModel):
    old_folder_name: str
    new_folder_name: str

class GetFolder(BaseModel):
    folder_name: str
    folder_id: str

class GetFoldersList(BaseModel):
    folders: list[GetFolder]
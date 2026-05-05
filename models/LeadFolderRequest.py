from pydantic import BaseModel


class AssignLeadToFolderRequest(BaseModel):
    lead_id: str
    folder_id: str


from pydantic import BaseModel, Field


class AssignLeadsToFolderRequest(BaseModel):
    lead_ids: list[str] = Field(min_length=1)
    folder_id: str

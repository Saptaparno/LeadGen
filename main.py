from fastapi import FastAPI
from routers.LeadGenerationRouter import lead_router
from routers.GetGeneratedLeadsRouter import getleads_router
from routers.UserRegistrationRouter import user_registration_router
from routers.UserLoginRouter import user_login_router
from routers.FolderRouter import (
    assign_lead_router,
    create_folder_router,
    delete_folder_router,
    edit_folder_router,
    folder_leads_router,
    get_all_folders_router,
)
from fastapi.middleware.cors import CORSMiddleware  
import uvicorn  

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(lead_router)
app.include_router(getleads_router)
app.include_router(user_registration_router)
app.include_router(user_login_router)
app.include_router(create_folder_router)
app.include_router(edit_folder_router)
app.include_router(delete_folder_router)
app.include_router(get_all_folders_router)
app.include_router(folder_leads_router)
app.include_router(assign_lead_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
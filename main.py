from fastapi import FastAPI
from routers.LeadGenerationRouter import lead_router
from routers.GetGeneratedLeadsRouter import getleads_router 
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

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
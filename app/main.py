from fastapi import FastAPI
from app.database import Base, engine
from app.routers import register,update,login,current_user,logout


app = FastAPI()



Base.metadata.create_all(bind=engine)

app.include_router(register.router)
app.include_router(login.router)
app.include_router(current_user.router)
app.include_router(update.router)
app.include_router(logout.router)





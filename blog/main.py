from fastapi import FastAPI
from . import models
from .database import engine
from .routers import blog, user, authentication



app = FastAPI()

models.Base.metadata.create_all(bind=engine) 

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)






# def get_db():
#     db = SessionLocal()
#     try: 
#         yield db
#     finally:
#         db.close()

# @app.post('/blog')
# def create(title,body):
#     return {'title': title, 'body': body}

# @app.post('/blog')
# def create(request: schemas.Blog):
#     return request


# @app.get('/blog', response_model=List[schemas.ShowBlog],tags=['blogs'])
# def all(db : Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs


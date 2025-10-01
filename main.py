# from fastapi import FastAPI
# from typing import Optional
# from pydantic import BaseModel

# app = FastAPI()

# @app.get('/')
# def index():
#     return {'data': 'blog list'}

# @app.get('/blog')
# def index():
#     # only get 10 published
#     return {'data': 'blog list'}


# @app.get('/blog')
# def index(limit=10, published: bool = True, sort: Optional[str] = None):
#     # only get 10 published
#     if published:
#         return {'data': f'{limit} published blogs from the db'}
#     else:
#         return{'data':f'{limit} blogs from the db'}



# @app.get('/blog/unpublished')
# def unpublished():
#     return{'data': 'all unpublished blogs'}

# return id in string 
# @app.get('/blog/{id}')
# def show(id):
#     return {'data': id}

# return id in number
# @app.get('/blog/{id}')
# def show(id: int):    
#     return {'data': id}

# return id in str
# @app.get('/blog/{id}')
# def show(id: str):    
#     return {'data': id}


#api docs - swagger/redocs





# @app.get('/blog/{id}/comments')
# def comments(id):
#     #fetch cmnts of blog with id = id
#     return {'data': {'1', '2'} }


# @app.get('/blog/{id}/comments')
# def comments(id, limit=10):
#     #fetch cmnts of blog with id = id
#     # return limit
#     return {'data': {'1', '2'} }


# class Blog(BaseModel):
#     title: str
#     body: str
#     published_at: Optional[bool]


# @app.post('/blog')
# def create_blog(blog: Blog):
#     return {'data': f"Blog is created with title as {blog.title}"}

# # @app.post('/blog')
# def create_blog(request: Blog):
#     return {'data': f"Blog is created with title as {request.title}"}

# @app.post('/blog')
# def create_blog():
#     return {'data': "Blog is created"}



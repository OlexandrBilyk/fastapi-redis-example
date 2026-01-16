from fastapi import FastAPI, HTTPException, status, Depends
from redis.asyncio import Redis
from typing import Optional
from dotenv import load_dotenv
import os
import json
from sqlalchemy.orm import Session
from db import get_db, Product
from models import ProductResponse

load_dotenv()

app = FastAPI()
r: Optional[Redis] = Redis(
    host=os.getenv('REDIS_HOST'),
    port=os.getenv('REDIS_PORT'),
    password=os.getenv('REDIS_PASSWORD'),
    ssl=False,
    decode_responses=True
)

@app.get('/movies/{id}', response_model=ProductResponse)
async def get_movies_by_id(id: int, db: Session = Depends(get_db)):
    try:
        cache = await r.get(str(id))
        print('працює')
    except Exception:
        print('бд лягла прода лягла все канец 1')
        cache = None

    
    if cache:
        return json.loads(cache)
    
    movie = db.query(Product).filter_by(id=id).first()

    if not movie: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='не знайдено все лежит аууууууууууууууууууу фікси')

    movie_data = ProductResponse.from_orm(movie).dict()

    try:
        await r.set(str(id), json.dumps(movie_data), ex=60)
        print('працює')
    except Exception:
        print('бд лягла прода лягла все канец 2')


    return movie
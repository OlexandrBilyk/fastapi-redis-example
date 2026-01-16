from sqlalchemy import create_engine, String
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column
from dotenv import load_dotenv
import os

load_dotenv()

DB_URL = os.getenv('DB_URL')

Base = declarative_base()

engine = create_engine(DB_URL)
Session = sessionmaker(engine)

class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(30))
    year: Mapped[int] = mapped_column()
    genre: Mapped[str] = mapped_column(String(50))
    rating: Mapped[float] = mapped_column()
    director: Mapped[str] = mapped_column(String(60))
    duration_min: Mapped[int] = mapped_column()


movies_data = {
    '1': {
        "title": "Inception",
        "year": 2010,
        "genre": ["Sci-Fi", "Action"],
        "rating": 8.8,
        "director": "Christopher Nolan",
        "duration_min": 148
    },
    '2': {
        "title": "Interstellar",
        "year": 2014,
        "genre": ["Sci-Fi", "Drama"],
        "rating": 8.6,
        "director": "Christopher Nolan",
        "duration_min": 169
    },
    '3': {
        "title": "The Matrix",
        "year": 1999,
        "genre": ["Sci-Fi", "Action"],
        "rating": 8.7,
        "director": "Wachowski Sisters",
        "duration_min": 136
    },
    '4': {
        "title": "A Silent Voice",
        "year": 2016,
        "genre": ["Drama", "Anime"],
        "rating": 8.2,
        "director": "Naoko Yamada",
        "duration_min": 130
    }
}

def add_movies_to_db(db, movies: dict):
    for movie_id, movie in movies.items():
        genre_str = ", ".join(movie["genre"])
        
        product = Product(
            id=int(movie_id),
            title=movie["title"],
            year=movie["year"],
            genre=genre_str,
            rating=movie["rating"],
            director=movie["director"],
            duration_min=movie["duration_min"]
        )
        db.add(product)
    db.commit()

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


if __name__ == '__main__':
    # Base.metadata.create_all(bind=engine)

    with Session() as session:
        add_movies_to_db(session, movies_data)

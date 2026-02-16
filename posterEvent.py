from pydantic import BaseModel

class PosterConfig(BaseModel):
    poster_style: str
    typography_style: str
    custom_art_style: str
    aspect_ratio: str
    size: str

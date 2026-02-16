from llama_index.core.workflow import StartEvent

class InspireStartEvent(StartEvent):
    topic: str
    tone: str
    language: str
    poster_style: str
    typography_style: str
    custom_art_style: str
    aspect_ratio: str
    size: str

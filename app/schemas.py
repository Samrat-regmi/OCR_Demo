from pydantic import BaseModel, Field

class OCRpath(BaseModel):
    image_path: str = Field(min_length=1, description="its an local path of the image file in the device")
    language: str = Field(default='English', description="the language of the image")

class OCRResponse(BaseModel):
    source: str = Field(min_length=1, description="the source of the image")
    text: str = Field(description="the text of the image")
    model_used: str = Field(description="the online model used")

from typing import Dict
from pydantic import BaseModel, Field

class PredictionResponse(BaseModel):
    predicted_category:str = Field(
        ...,
        description='Predicted category of the user',
        example='Low'
    )
    confidence:float = Field(
        ...,
        description='Confidence of the prediction',
        example=0.9
    )
    class_probabilities:Dict[str,float] = Field(
        ...,
        description='Probabilities of all classes',
        example={
            'Low': 0.9,
            'Medium': 0.05,
            'High': 0.05
        }
    )
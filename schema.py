from pydantic import BaseModel
from typing import Literal

class refund_Schema(BaseModel):
    refund_reason:str
    refund_summary:str

    

class  review_schema(BaseModel):
    sentiment:Literal[
        'positive',
        'neutral',
        'negative',
    ]
    review_summary:str

class complaint_Schema(BaseModel):
    complaint:str
    highlight:str


class return_schema(BaseModel):
    return_reason:str
    return_time:str

class classify_problem(BaseModel):
    problem:Literal['reorder',
                    'return',
                    'refund',
                    'complaints',
                    'review',]
    
    extracted_context:str    
    


    
    

    
from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel

app = FastAPI()

"""
    Option should contain:
     - Name : String
     - Votes: Integer

    Polls should contain :
    - title : String
    - id : Integer
    - description : String
    - dcategoryu : String
    - options : [list]
    - allow multiple votes : Boolean
    - is_public: Boolean
    - created_at: datetime
"""
all_my_polls
import os

#1. Typed DICT

from typing import TypedDict

class State(TypedDict):
    topic : str
    summary : str
    score : int
    
#2. pydantic approach

from pydantic import BaseModel, field_validator

class State(BaseModel):
    topic : str
    summary : str = ""
    score : int
    
    @field_validator
    def score_positive(cls, v):
        if v < 0:
            raise ValueError("score must be positive")
        
        
#3. Standard python dataclass

from dataclasses import dataclass, field

@dataclass
class State:
    topic : str = ""
    summary : str = ""
    messages : list = field(default_factory=list)
    
    
 #4. Using langgraph
 
class State(MessagesState):
        user_name : str
        language : str
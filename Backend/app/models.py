from typing import List, Literal, Optional
from pydantic import BaseModel

class Location(BaseModel):
    sequence: int
    displayName: str

class Day(BaseModel):
    description: str
    locations: List[Location]
    travelDuration: str
    difficulty: Literal["Easy", "Medium", "Challenging", "Hard"]
    foodService: List[Literal["Breakfast", "Lunch", "Dinner"]]
    transportation: List[Literal["Bus", "Car", "Jeep", "Plane", "Walk"]]
    accommodation: Literal["Hotel", "Tea House", "Home Stay", "Camping"]

class Package(BaseModel):
    title: str
    description: str
    days: List[Day]

class PackageResponse(BaseModel):
    packages: List[Package]

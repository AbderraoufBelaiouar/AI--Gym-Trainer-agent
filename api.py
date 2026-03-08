from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List
from dotenv import load_dotenv
import os
from google import genai
import json
app = FastAPI()
load_dotenv()


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


class Exercise(BaseModel):
    name: str = Field(description="Name of the exercise")
    sets: int = Field(description="Number of sets")
    reps: str = Field(description="Number of repetitions or duration (e.g. '10-12' or '30 sec')")

class WorkoutDay(BaseModel):
    day_name: str = Field(description="E.g., Day 1: Chest & Triceps, or Rest Day")
    exercises: List[Exercise] = Field(description="List of exercises for the day, empty if rest day")

class GymPlan(BaseModel):
    plan: List[WorkoutDay] = Field(description="The full workout plan for the entire requested duration (e.g., 28 to 31 days)")


class UserInfo(BaseModel):
    age: int
    weight: float
    height: float
    goal: str
    experience: str
    days_per_week: int
    session_duration: str
    equipment: str
    injuries: str


@app.post("/generate_plan/")
async def read_root(userInfo: UserInfo):
    prompt = f"""
    You are a professional personal fitness trainer.
    Create a highly personalized 1-month gym plan for a client with the following profile:
    - Age: {userInfo.age} | Weight: {userInfo.weight} kg | Height: {userInfo.height} cm
    - Main Goal: {userInfo.goal}
    - Experience Level: {userInfo.experience}
    - Availability: {userInfo.days_per_week} days per week, {userInfo.session_duration} per session
    - Equipment: {userInfo.equipment}
    - Injuries/Limitations: {userInfo.injuries if userInfo.injuries else 'None'}
    """
    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": GymPlan,
        }
    )
    return {"plan": json.loads(response.text)}

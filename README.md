# 💪 AI Personal Trainer Application

Welcome to the **AI Personal Trainer**! This project is a full-stack web application that leverages the power of Google's Gemini AI to instantly generate highly personalized, structured gym workout plans.

## 🌟 What This Project Does 

This application takes the guesswork out of fitness by acting as a virtual personal trainer. Here is the full workflow of what is happening under the hood:

### 1. The Frontend (Streamlit)
- **User Input Collection**: The app presents a sleek, dark-themed UI (built with Streamlit and custom CSS) that asks the user for their biometric data and fitness profile:
  - Age, Weight, Height
  - Main Goal (e.g., "lose fat", "build muscle")
  - Experience Level (Beginner, Intermediate, Advanced)
  - Availability & Session Duration
  - Available Equipment & Injuries
- **The Delivery**: Once the user hits "Generate Plan 🚀", the frontend sends all this structured data as a JSON payload via an HTTP POST request to the backend.

### 2. The Backend (FastAPI + Pydantic)
- **Data Validation**: A FastAPI server receives the request. It uses Pydantic schemas (`UserInfo`) to strictly validate that all the required data types (like age as an integer, weight as a float) are correct.
- **The Prompt**: The backend constructs a highly detailed prompt instructing the AI to act as a professional personal trainer, injecting the user's specific details.
- **Structured AI Generation**: Instead of letting the AI reply with unpredictable text, the app uses **Gemini's Structured Outputs feature**. We pass a strict Pydantic `GymPlan` schema to the `generate_content` call. This forces the Gemini model to respond with a mathematically perfect, parseable JSON object containing days, exercises, sets, and reps.

### 3. The Result (Streamlit UI Rendering)
- **Processing**: The backend sends the generated JSON back to the frontend.
- **Display**: Streamlit parses this JSON and dynamically renders:
  - **Summary Metrics**: Instantly calculating and displaying the total days, workout days, and rest days.
  - **Interactive Expanders**: Building beautifully nested dropdowns for each day of the routine.
  - **YouTube Integrations**: Automatically generating clickable "📺 Watch Tutorial" links that search YouTube for every single exercise recommended by the AI.

---

## 🛠️ Tech Stack
- **Backend**: FastAPI, Python
- **Frontend**: Streamlit
- **AI Integration**: `google-genai` SDK (Gemini Models)
- **Data Schemas**: Pydantic

---

## 🚀 How to Run the Project Locally

To run this project on your own machine, you will need two terminal windows running simultaneously.

### 1. Setup & Requirements
Ensure you have a `.env` file in the root directory containing your API key:
```env
GEMINI_API_KEY="your_api_key_here"
```

Activate your virtual environment and install the dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start the Backend API (Terminal 1)
Run the FastAPI server 
```bash
source venv/bin/activate
fastapi dev api.py 
```

### 3. Start the Frontend App (Terminal 2)
Run the Streamlit frontend. It will automatically open the app in your local browser.
```bash
source venv/bin/activate
streamlit run frontend.py
```
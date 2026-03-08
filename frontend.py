import streamlit as st
import requests

st.set_page_config(page_title="AI Personal Trainer 💪", page_icon="🏋️", layout="centered")

# Custom CSS injected into the Streamlit app
st.markdown("""
<style>
    /* Dark Theme & Neon Accents */
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    /* Customize the main title */
    h1 {
        color: #00f2fe !important;
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
    }
    /* Style the submit button */
    .stButton>button {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.6rem 1rem;
        font-weight: 700;
        font-size: 1.1rem;
        transition: transform 0.2s;
        width: 100%;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        color: white;
    }
    /* Metric styling */
    div[data-testid="stMetricValue"] {
        color: #00f2fe;
    }
</style>
""", unsafe_allow_html=True)

st.title("💪 AI Personal Trainer")
st.markdown("<p style='text-align: center; color: #a0aec0;'>Answer a few questions and get your personalized gym plan instantly.</p>", unsafe_allow_html=True)

with st.form("trainer_form"):
    st.markdown("### 🧑 Tell us about yourself")
    colA, colB, colC = st.columns(3)
    age = colA.number_input("🎂 Age", min_value=12, max_value=100, value=25)
    weight = colB.number_input("⚖️ Weight (kg)", min_value=30.0, max_value=200.0, value=70.0)
    height = colC.number_input("📏 Height (cm)", min_value=120.0, max_value=250.0, value=170.0)

    st.markdown("### 🏃 Your Fitness Profile")
    goal = st.text_input("🎯 What’s your fitness goal? (e.g. build muscle, lose fat, stay fit)")
    experience = st.selectbox("🔥 Your experience level:", ["Beginner", "Intermediate", "Advanced"])
    
    colD, colE = st.columns(2)
    days_per_week = colD.slider("📅 Days per week available?", 1, 7, 4)
    session_duration = colE.selectbox("⏱️ Preferred session duration?", ["30 mins", "45 mins", "60 mins", "90 mins"])
    
    equipment = st.text_area("🏋️ What equipment do you have? (e.g. gym access, dumbbells only, bodyweight)")
    injuries = st.text_input("🩹 Any injuries? (Leave blank if none)")
    
    submitted = st.form_submit_button("Generate Plan 🚀")

API_URL = "http://127.0.0.1:8008/generate_plan/"  
if submitted:
    if not goal or not equipment:
        st.warning("⚠️ Please fill in all fields before submitting.")
    else:
        with st.spinner("Generating your gym plan..."):
            response = requests.post(API_URL, json={
                "age": age,
                "weight": weight,
                "height": height,
                "goal": goal,
                "experience": experience,
                "days_per_week": days_per_week,
                "session_duration": session_duration,
                "equipment": equipment,
                "injuries": injuries
            })

            if response.status_code == 200:
                # The API returns {"plan": {"plan": [...]}} due to GymPlan schema structure
                plan_data = response.json().get("plan", {}).get("plan", [])
                
                if not plan_data:
                    # Fallback in case the schema wasn't fully adhered
                    st.success("🏋️ Here’s your personalized plan:")
                    st.write(response.json())
                else:
                    st.success("🏋️ Here’s your structured personalized plan:")
                    st.balloons()
                    
                    # Calculate stats
                    total_days = len(plan_data)
                    workout_days = sum(1 for d in plan_data if d.get("exercises"))
                    rest_days = total_days - workout_days
                    
                    # Display metrics
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Total Days", total_days)
                    col2.metric("Workout Days", workout_days)
                    col3.metric("Rest Days", rest_days)
                    
                    st.divider()
                    
                    for day in plan_data:
                        with st.expander(day.get("day_name", "Workout Day"), expanded=True):
                            exercises = day.get("exercises", [])
                            if not exercises:
                                st.write("🛋️ Rest Day. Focus on recovery!")
                            else:
                                for ex in exercises:
                                    ex_name = ex.get('name', 'Exercise')
                                    search_query = ex_name.replace(' ', '+').lower()
                                    youtube_url = f"https://www.youtube.com/results?search_query=how+to+do+{search_query}"
                                    
                                    st.markdown(f"**{ex_name}**  \u2014  [📺 Watch Tutorial]({youtube_url})")
                                    st.write(f"- Sets: {ex.get('sets', 0)} | Reps/Duration: {ex.get('reps', '-')} ")
            else:
                st.error("❌ Something went wrong. Make sure the FastAPI server is running.")
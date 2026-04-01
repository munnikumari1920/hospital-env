from fastapi import FastAPI
import streamlit as st
from env import HospitalEnv
from agent import priority_agent
import threading
import uvicorn
import streamlit.web.cli as stcli
import sys

# FastAPI app
api = FastAPI()

@api.post("/reset")
def reset():
    return {"message": "Environment reset successful"}

# Streamlit UI
st.title("🏥 Smart Hospital Queue Optimizer")

env = HospitalEnv()

if "state" not in st.session_state:
    st.session_state.state = env.reset()

st.write("### Patients Queue")
st.write(st.session_state.state["patients"])

action = st.number_input("Select patient index", min_value=0, max_value=4, step=1)

if st.button("Assign Doctor"):
    new_state, reward, done = env.step(action)
    st.session_state.state = new_state

    st.write("Updated Queue:", new_state["patients"])
    st.write("Reward:", reward)

    if done:
        st.success("Simulation Complete")

if st.button("Run AI Agent"):
    patients = st.session_state.state["patients"]
    action = priority_agent(patients)

    new_state, reward, done = env.step(action)
    st.session_state.state = new_state

    st.write("AI selected patient:", action)
    st.write("Updated Queue:", new_state["patients"])
    st.write("Reward:", reward)

    if done:
        st.success("Simulation Complete")

# 👇 IMPORTANT: Ye block bahar hona chahiye
if __name__ == "__main__":

    def run_streamlit():
        sys.argv = ["streamlit", "run", "app.py"]
        stcli.main()

    def run_api():
        uvicorn.run(api, host="0.0.0.0", port=8000)

    threading.Thread(target=run_api).start()
    run_streamlit()
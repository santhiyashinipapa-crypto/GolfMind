import streamlit as st

st.set_page_config(page_title="GolfMind", page_icon="⛳", layout="wide")

st.title("⛳ GolfMind")
st.write("AI-powered golf business analytics dashboard")

import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "golf_eda_practice_dataset.csv"
df = pd.read_csv(DATA_PATH)

active = df[df["cancelled"] == 0]
no_show_rate = (1 - active["players_showed"].sum() / active["players_booked"].sum()) * 100

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total bookings", len(df))
col2.metric("Players booked", int(df["players_booked"].sum()))
col3.metric("Players attended", int(df["players_showed"].sum()))
col4.metric("Total revenue", f"{df['revenue'].sum():,.2f}")

col5, col6, col7 = st.columns(3)
col5.metric("Cancellation rate", f"{df['cancelled'].mean() * 100:.1f}%")
col6.metric("No-show rate", f"{no_show_rate:.1f}%")
col7.metric("Average lead time", f"{df['lead_time_days'].mean():.1f} days")

st.subheader("Revenue by golf course")
st.bar_chart(df.groupby("course_name")["revenue"].sum())

left, right = st.columns(2)

with left:
    st.subheader("Bookings by season")
    st.bar_chart(df.groupby("season").size())

with right:
    st.subheader("Cancellations by booking channel")
    st.bar_chart(df.groupby("booking_channel")["cancelled"].sum())
    
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from agents.ai_insights_agent import generate_insights

st.subheader("AI business insights and recommendations")

if st.button("Generate insights"):
    with st.spinner("AI is analysing..."):
        st.session_state["insights"] = generate_insights()
    if st.session_state["insights"] is None:
        st.error("Could not generate insights. Check the terminal for details.")

if st.session_state.get("insights"):
    st.markdown(st.session_state["insights"])
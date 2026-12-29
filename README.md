# ⛳ GolfMind

AI-powered golf business analytics dashboard built with Python.
![GolfMind dashboard](screenshots/dashboard.png)

## Features
- KPIs: bookings, players, revenue, cancellation rate, no-show rate, lead time
- Charts: revenue by course, bookings by season, cancellations by channel
- AI business insights and recommendations using the Gemini API

## Architecture
- Data Analyst Agent: analyses the CSV data with pandas
- AI Insights Agent: sends the results to Gemini
- Orchestrator: runs the agents in the terminal
- Dashboard: Streamlit app that shows KPIs, charts and AI insights

## Setup
1. `pip install -r requirements.txt`
2. Create a `.env` file containing `GEMINI_API_KEY=your_key_here`
3. `streamlit run dashboard/app.py`
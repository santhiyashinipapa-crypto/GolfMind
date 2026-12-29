from google import genai
from agents.data_analyst_agent import get_analysis_results
from utils.config import GEMINI_API_KEY


def generate_insights():
    results = get_analysis_results()

    prompt = f"""
    You are a golf business analyst.
    Total revenue: {results["total_revenue"]}
    Highest revenue course: {results["best_course"]}
    Season with most bookings: {results["best_season"]}
    Channel with most cancellations: {results["highest_cancel_channel"]}
    Cancellations from that channel: {results["channel_cancellation_count"]}
    Total cancellations, all channels: {results["total_cancellations"]}
    Give 3 short insights and 3 practical recommendations.
    Use only this data. Do not invent numbers.
    Do not say "majority" unless a value is more than half of its total.
    Do not add currency symbols.
    """

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        print("\nAI BUSINESS INSIGHTS")
        print(response.text)
        return response.text.replace("$", "")
    except Exception as error:
        print("AI insights could not be generated:", error)
        return None
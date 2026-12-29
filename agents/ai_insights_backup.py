# Import analysis results from Data Analyst Agent
from agents.data_analyst_agent import get_analysis_results

# Create AI Insights function
def generate_insights():

    # Get results from Data Analyst Agent
    results = get_analysis_results()

    # Store analysis values
    best_course = results["best_course"]
    best_season = results["best_season"]
    highest_cancel_channel = results["highest_cancel_channel"]
    total_revenue = results["total_revenue"]
    total_cancellations = results["total_cancellations"]

    # Display business insights
    print("GOLFMIND AI INSIGHTS")
    print("--------------------")

    print("\n1. Revenue Insight")
    print(best_course, "is generating the highest revenue.")

    print("\n2. Booking Insight")
    print(best_season, "season has the highest bookings.")

    print("\n3. Cancellation Insight")
    print(highest_cancel_channel, "channel has the highest cancellations.")

    print("\n4. Total Revenue")
    print("Total Revenue:", round(total_revenue, 2))

    print("\n5. Total Cancellations")
    print("Total Cancellations:", total_cancellations)


# Run the function
generate_insights()
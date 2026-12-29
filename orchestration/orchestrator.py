# Import AI Insights Agent
from agents.ai_insights_agent import generate_insights


# Create Orchestrator function
def run_golfmind():

    print("WELCOME TO GOLFMIND")
    print("===================")

    print("\nStarting GolfMind Agents...")

    # Run AI Insights Agent
    generate_insights()

    print("\nGolfMind Analysis Completed Successfully!")


# Start GolfMind
if __name__ == "__main__":
    run_golfmind()
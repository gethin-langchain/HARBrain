# Importing OS module to access environment variables
import os

# Importing load_dotenv to load environment variables from a .env file into the environment
from dotenv import load_dotenv

# Importing the llm_summary_node function from harbrain.llm to test the LLM summary functionality
from harbrain.llm import llm_summary_node

# Load variables from .env automatically into the environment
load_dotenv()

# Main function to test the llm_summary_node by sending to OpenAI API to make sure connectivity works
def main():
    # Ensure OPENAI_API_KEY is set in the environment when variables are loaded
    api_key = os.getenv("OPENAI_API_KEY")
    # If the API key is not found throw and error to check the env file
    if not api_key:
        raise EnvironmentError(
            "ERROR: OPENAI_API_KEY not found in environment or .env file.\n"
            "Please add OPENAI_API_KEY=sk-... to your .env file."
        )

    # Minimal har analysis to pass through to the llm_summary_node for testing
    state = {
        "analysis": {
            "latency": {"total_requests": 5, "avg_time_ms": 200},
            "errors": {"error_count": 1},
            "slow_requests": [],
            "by_domain": {},
            "by_endpoint": {},
        },
        "summary": "Summary of results.",
    }


    print("\nTesting is starting here: (Using the llm_summary_node and sending to OpenAI")

    # Try to call the function and if it fails throw an error 
    try:
        output = llm_summary_node(state)
        print("\nLLM node executed successfully.\n")
        print(output["llm_summary"])

    except Exception as e:
        print("\nLLM node failed:")
        print(e)
        print()
        raise

# Run the main function above
if __name__ == "__main__":
    main()

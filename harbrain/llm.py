# Imports the traceable decorator from langsmith to enable tracing of function calls and their data flow and to validate inputs and outputs
from langsmith import traceable

# Import the ChatOpenAI class from the langchain_openai module allows me to specify the OpenAI chat model.
from langchain_openai import ChatOpenAI

# Enables tracing for the following functions in LangSmith
@traceable
def llm_summary_node(state: dict):
    # Creating an OpenAI LLM and specifying the desired model, temperature set to 0.3 for more focused output, and max tokens to limit response length to avoid excessive output based on input data.
    # Specify timeout and retries options aswell but I dont expect difficulties with the basic calls being sent here
    llm = ChatOpenAI(model="gpt-4.1", temperature=0.3, max_tokens=300)

    # Get the analysis data and earlier text summary
    analysis = state.get("analysis")
    summary_text = state["summary"]

    # Validates if the data is present to avoid sending incomplete data to the LLM
    if not analysis or not summary_text:
        # Return a warning if data is missing
        return {"llm_summary": "Error: Missing analysis or summary data", "analysis": analysis}

    # Prompt sent to the model - This prompt instructs the model to generate a detailed and structured report 
    # Based on the provided HAR analysis and summary and specifies restrictions mitigating hallucinated data
    prompt = (
        "You are an expert network performance engineer.\n Your task is to analyze the following HAR analysis results and the basic summary provided.\n"
        "Write a highly readable, clear, concise explanation of these HAR results.\n\n"
        "=== Raw Computed Analysis ===\n"
        f"{analysis}\n\n"
        "=== Basic Summary ===\n"
        f"{summary_text}\n\n"
        "You MUST include key metrics such as average latency, error rates, and throughput."
        "You MUST highlight any significant issues or anomalies found in the data."
        "You MUST provide actionable recommendations for improving network performance based on the analysis."
        "You MUST NOT generate any fictional data."
        "Now produce a clean, structured natural-language report:"
    )

    # Call the OpenAI model with the constructed prompt to generate the output
    result = llm.invoke(prompt)

    # Return structured output back to LangGraph to display
    return {"llm_summary": result.content, "analysis": state["analysis"]}

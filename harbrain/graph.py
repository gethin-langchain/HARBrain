# Using the built function in the utils.py to load and extract data from a HAR file.
from harbrain.utils import load_har_file, extract_entries

# Using the built functions in the analysis.py to manipulate the data identified from the HAR
# and provide key data to the user regarding latency, error stats, request speeds, and group the data by domain and endpoints.
from harbrain.analysis import (
    backend_latency_stats,
    slow_requests,
    error_rate,
    group_by_domain,
    group_by_endpoint,
)

# Imports the tool decorator from langchain.tools to make functions available as tools in LangChain
from langchain.tools import tool

# Imports the traceable decorator from langsmith to enable tracing of function calls and their data flow and to validate inputs and outputs
from langsmith import traceable

# Import the StateGraph class from langgraph which defines the structure of the graph nodes, edges and name
from langgraph.graph import StateGraph, START, END

# Import the llm_summary_node function from llm.py to use as a node in the graph
from harbrain.llm import llm_summary_node

# Makes this function available as a tool in LangChain and enables tracing in LangSmith
# @traceable is outermost so LangSmith traces the full tool invocation
@traceable
@tool
# Function that calculates the backend latency statistics
def compute_latency(entries: list):
    """ Calculates the backend latency statistics for the given HAR entries"""
    return backend_latency_stats(entries)

# Makes this function available as a tool in LangChain and enables tracing in LangSmith
# @traceable is outermost so LangSmith traces the full tool invocation
@traceable
@tool(description="Extracts the slow requests from the HAR entries based on a threshold")
# Function that extracts any slow requests that are higher that the threshold
def compute_slow_requests(entries: list):
    return slow_requests(entries)

# Makes this function available as a tool in LangChain and enables tracing in LangSmith
# @traceable is outermost so LangSmith traces the full tool invocation
@traceable
@tool(description="Extracts the error rate statistics from the HAR entries")
# Function that calculates the error rate in the HAR requests
def compute_error_rate(entries: list):
    return error_rate(entries)

# Makes this function available as a tool in LangChain and enables tracing in LangSmith
# @traceable is outermost so LangSmith traces the full tool invocation
@traceable
@tool(description="Groups HAR entries by domain")
# Function that groups the entries by domain
def compute_group_entries_by_domain(entries: list):
    return group_by_domain(entries)

# Makes this function available as a tool in LangChain and enables tracing in LangSmith
# @traceable is outermost so LangSmith traces the full tool invocation
@traceable
@tool(description="Groups HAR entries by endpoint")
# Function that groups the entries by endpoint
def compute_group_entries_by_endpoint(entries: list):
    return group_by_endpoint(entries)

# Enables tracing for the following functions in LangSmith
@traceable
# Function to load the HAR file from the specified path
def load_har_node(state: dict):
    har_json = load_har_file(state["har_path"])
    return {"har_json": har_json}

# Enables tracing for the following functions in LangSmith
@traceable
# Function to extract entries from the loaded HAR JSON
def extract_entries_node(state: dict):
    entries = extract_entries(state["har_json"])
    return {"entries": entries}

# Enables tracing for the following functions in LangSmith
@traceable
# Function to perform analysis on the extracted entries using the defined tools
def analysis_node(state: dict):
    entries = state["entries"]
    results = {
        "latency": compute_latency.invoke({"entries": entries}),
        "slow_requests": compute_slow_requests.invoke({"entries": entries}),
        "errors": compute_error_rate.invoke({"entries": entries}),
        "by_domain": compute_group_entries_by_domain.invoke({"entries": entries}),
        "by_endpoint": compute_group_entries_by_endpoint.invoke({"entries": entries}),
    }
    return {"analysis": results}

# Enables tracing for the following functions in LangSmith
@traceable
# Function to summarise the key analysis results
def summary_node(state: dict):
    a = state["analysis"]
    summary = (
        f"Summary:\n"
        f"- Requests: {a['latency']['total_requests']}\n"
        f"- Avg Latency: {a['latency']['avg_time_ms']} ms\n"
        f"- Error Count: {a['errors']['error_count']}\n"
        f"- Error Rate: {a['errors']['error_rate']*100:.2f}%\n"
        f"- Slow Requests (>300ms): {len(a['slow_requests'])}\n"
        f"- Domains: {len(a['by_domain'])}\n"
        f"- Endpoints: {len(a['by_endpoint'])}\n"
    )
    return {"summary": summary, "analysis": state["analysis"]}

# Define the nodes, edges and name of the graph to display in langgraph UI
# Using StateGraph to build the graph correctly
builder = StateGraph(dict)

# Adding each of the nodes to the graph
builder.add_node("load_har", load_har_node)
builder.add_node("extract_entries", extract_entries_node)
builder.add_node("analysis", analysis_node)
builder.add_node("summary", summary_node)

# Adding the LLM summary node from llm.py
builder.add_node("llm_summary", llm_summary_node)

# Adding each of the edges this defines the flow of the graph
builder.add_edge(START, "load_har")
builder.add_edge("load_har", "extract_entries")
builder.add_edge("extract_entries", "analysis")
builder.add_edge("analysis", "summary")
builder.add_edge("summary", "llm_summary")
builder.add_edge("llm_summary", END)

# This how what is referred to in the langgraph.json to load the graph
# It will compile the graph using the defined nodes and edges above
harbrain_graph = builder.compile()

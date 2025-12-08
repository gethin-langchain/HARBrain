# Imports the Client class from langsmith to interact with LangSmith datasets to create and manage datasets
from langsmith import Client
# Imports the harbrain_graph from the harbrain.graph module to run the HARBrain LangGraph
from harbrain.graph import harbrain_graph
# Import os module to handle environment variables and file paths
import os
# Import load_dotenv to load environment variables from a .env file
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# This initializes the LangSmith client to interact with the LangSmith API
client = Client()

# This is the dataset name that im evaluating against that was created in the script create_basic_dataset.py
dataset_name = "harbrain_advance_eval"

# This declares a variable to hold the dataset id after fetching it 
# Fetches all the datasets and loops through them to find the one with the matching name
dataset_id = None
datasets = client.list_datasets()
for dataset in datasets:
    if dataset.name == dataset_name:
        dataset_id = dataset.id
        break

# if dataset id is empty then throw the message below
if not dataset_id:
    raise ValueError(f"Dataset '{dataset_name}' not found")

# Fetch dataset examples
examples = client.list_examples(dataset_id=dataset_id)

# Loop over all of the examples pulled previously and run the harbrain_graph on each input
# Then compare whats in the output against the expected output
for example in examples:
    inputs = example.inputs
    expected = example.outputs
    result = harbrain_graph.invoke(inputs)
    output_text = result.get("llm_summary", "")

    print(f"Example ID: {example.id}")
    print("Expected contains:", expected.get("contains", []))
    # Restrciting output snippet to first 200 characters to avoid clutter on the terminal
    print("Output snippet:", output_text[:200], "...")

    # Check if expected strings are in output to validate the response
    for check_str in expected.get("contains", []):
        if check_str in output_text:
            print(f"✅ Found '{check_str}'")
        else:
            print(f"❌ Missing '{check_str}'")
    print("-" * 50)

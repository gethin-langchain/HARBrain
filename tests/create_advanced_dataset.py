# Imports the Client class from langsmith to interact with LangSmith datasets to create and manage datasets
from langsmith import Client
# Import os module to handle environment variables and file paths
import os
# Import load_dotenv to load environment variables from a .env file
from dotenv import load_dotenv
# Import json module to read and parse JSON lines from the dataset file
import json

# Load environment variables from .env
load_dotenv()

# This initializes the LangSmith client to interact with the LangSmith API
client = Client()

# This is the dataset name that I want to create or check if it exists
dataset_name = "harbrain_advance_eval"

# This is the file path to the JSONL file that contains the dataset entries
dataset_file_path = "langsmith_dataset_testing/advanced_har_testing.jsonl"

# I'm testing to see if the dataset already exists
# If it doesnt exist then it will create a new dataset with the specified name and description
try:
    dataset = client.get_dataset(dataset_name)
    print(f"Dataset already exists: {dataset_name}")
except Exception:
    print(f"Dataset does not exist, creating {dataset_name}...")
    dataset = client.create_dataset(
        dataset_name=dataset_name,
        description="Evaluation dataset for HAR analysis and graph evaluation",
        metadata={"source": "example"}
    )

# Declaring a list to hold the entries
# Because i am storing the test data in a JSONL file i need to read entries from the JSONL file
# With validation to skip any wrong JSON lines
entries = []
with open(dataset_file_path, "r") as file:
    for line in file:
        try:
            entry = json.loads(line.strip())
            entries.append(entry)
        except json.JSONDecodeError:
            print(f"Skipping invalid JSON line: {line}")

# Loops over each entry in the entries list to add them to the dataset
# Add entries to the dataset
for entry in entries:
    input_data = entry.get("input")
    expected_data = entry.get("expected")
    # Validates that input and output exists before creating
    if input_data and expected_data:
        client.create_example(
            dataset_id=dataset.id,
            inputs=input_data,
            outputs=expected_data
        )
        print(f"Added example with input: {input_data} and expected: {expected_data['contains']}")
    else:
        print(f"Skipping incomplete entry: {entry}")

print(f"Dataset '{dataset_name}' is ready with examples.")

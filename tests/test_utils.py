# Using the built function in the utils.py to load and extract data from a HAR file.
from harbrain.utils import load_har_file, extract_entries

# Path to the testdata files to test
har_file_path = "dataset/sample1.har"

# This is going to call function from utils.py to load and extract data from the HAR file.
har_json = load_har_file(har_file_path)

# Extract the entries using the function in utils.py
entries = extract_entries(har_json)

# Outputs the total entries and first 5 entries for verification
print(f"Total requests found: {len(entries)}")
for entry in entries[:5]:  
    print(entry)
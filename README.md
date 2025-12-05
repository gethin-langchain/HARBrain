```
$$\   $$\  $$$$$$\  $$$$$$$\   $$$$$$$\                     $$\           
$$ |  $$ |$$  __$$\ $$  __$$\  $$  __$$\                    \__|          
$$ |  $$ |$$ /  $$ |$$ |  $$ | $$ |  $$ | $$$$$$\  $$$$$$\  $$\ $$$$$$$\  
$$$$$$$$ |$$$$$$$$ |$$$$$$$  | $$$$$$$\ |$$  __$$\ \____$$\ $$ |$$  __$$\ 
$$  __$$ |$$  __$$ |$$  __$$<  $$  __$$\ $$ |  \__|$$$$$$$ |$$ |$$ |  $$ |
$$ |  $$ |$$ |  $$ |$$ |  $$ | $$ |  $$ |$$ |     $$  __$$ |$$ |$$ |  $$ |
$$ |  $$ |$$ |  $$ |$$ |  $$ | $$$$$$$  |$$ |     \$$$$$$$ |$$ |$$ |  $$ |
\__|  \__|\__|  \__|\__|  \__| \_______/ \__|      \_______|\__|\__|  \__|
```                                                                      

## Stage 0: Setup and activate the venv, then specify the path for the test scripts to know where to look for modules.
```
python3 -m venv venv 
source venv/bin/activate
export PYTHONPATH=$(pwd)
```

## Stage 1: Build basic HAR file handling and data extractor
harbrain/utils.py - Contains the functions to load and handle the HAR files passed in for analyis
tests/test_utils.py - This tests the utils.py to ensure the file handling and extractor was working
dataset/sample1.har - This is sample data that was passed to verify the extraction of the relevant data was working.

## Stage 2: Add functions to manipulate and parse the HAR data into meaningful statistics 
harbrain/analysis.py - Contains the functions to identify latency statistices, calculate error rates, identify any slow requests, group the different requests by domain and by endpoint
tests/test_analyis.py - This tests the analysis.py functions that was created to verify that they are handling the data correctly.
dataset/sample2.har - This is the sample data that was passed to verify if the analysis functions worked and caluclated correctly.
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

## Stage 1: Build basic HAR file handling and data extractor
harbrain/utils.py - Contains the functions to load and handle the HAR files passed in for analyis
tests/test_utils.py - This tests the utils.py to ensure the file handling and extractor was working
dataset/sample1.har - This is sample data that was passed to verify the extraction of the relevant data was working.
```
$$\   $$\  $$$$$$\  $$$$$$$\   |$$$$$$$\                     $$\           
$$ |  $$ |$$  __$$\ $$  __$$\  |$$  __$$\                    \__|          
$$ |  $$ |$$ /  $$ |$$ |  $$ | |$$ |  $$ | $$$$$$\  $$$$$$\  $$\ $$$$$$$\  
$$$$$$$$ |$$$$$$$$ |$$$$$$$  | |$$$$$$$\ |$$  __$$\ \____$$\ $$ |$$  __$$\ 
$$  __$$ |$$  __$$ |$$  __$$<  |$$  __$$\ $$ |  \__|$$$$$$$ |$$ |$$ |  $$ |
$$ |  $$ |$$ |  $$ |$$ |  $$ | |$$ |  $$ |$$ |     $$  __$$ |$$ |$$ |  $$ |
$$ |  $$ |$$ |  $$ |$$ |  $$ | |$$$$$$$  |$$ |     \$$$$$$$ |$$ |$$ |  $$ |
\__|  \__|\__|  \__|\__|  \__|  \_______/ \__|      \_______|\__|\__|  \__|
```                                                                     

# Outlining my build processes
## Stage 0: Setup and activate the venv, then specify the path for the test scripts to know where to look for modules.
```
python3 -m venv venv 
source venv/bin/activate
export PYTHONPATH=$(pwd)
```

## Stage 1: Build basic HAR file handling and data extractor
- harbrain/utils.py - Contains the functions to load and handle the HAR files passed in for analyis.  
- tests/test_utils.py - This tests the utils.py to ensure the file handling and extractor was working.  
- dataset/sample1.har - This is sample data that was passed to verify the extraction of the relevant data was working.

## Stage 2: Add functions to manipulate and parse the HAR data into meaningful statistics 
- harbrain/analysis.py - Contains the functions to identify latency statistices, calculate error rates, identify any slow requests, group the different requests by domain and by endpoint
- tests/test_analyis.py - This tests the analysis.py functions that was created to verify that they are handling the data correctly.
- dataset/sample2.har - This is the sample data that was passed to verify if the analysis functions worked and caluclated correctly.

## Stage 3: Added requirements file to prepare for the required packages needed, added graph to outline the nodes and edges, gitignore to avoid unwanted files
```
pip install -r requirements
```
- requirements.txt - Install Langchain to build the LLM, Langsmith to evaluate the LLM, openai to access the gpt-4o-mini LLM, python-dev loads .env file, langraph (See below), langgraph-cli[inmem] this is used to display the langgraph locally in UI  
    - **Note: Langgraph helps split up the process into multi-step processes to track - Node (each step in a process), Edge (how data moves between process to process), State (data that moves between nodes)** 
- harbrain/graph.py - Splits the processes into nodes to be able to track each step of the processes individually
- tests/test_graph.py - This tests the graph.py to validate that it was created correctly and to verify that they are handling the data correctly.
- dataset/sample3.har - This is the sample data that was passed to verify if the graph functions worked and caluclated correctly.
__init__.py - Adding this just to conform with the "norm" package of python to and to avoid compatibility issues
- .gitignore - Added to prevent any unwanted directories/files from being pushed i.e. venv, pycache
- .env - This stores my apikeys (This is not being pushed but im documenting the process to remember)
- **To Do: Reminder to add the group by functions in for Stage 4**

## Stage 4: Adding the example .env file to document, adding more changes to README, and adding the missing group by endpoint/domain functions from the graph.py file, added a newer larger dataset called
- .env.example - This outlines the API keys and environment variables for OpenAI and Langsmith
- harbrain/graph.py - Added the missing functions the group by endpoint and domain and then updated the analysis and summary function nodes to include the group by
- dataset/sample4.har - Larger dataset created up to 50 network requests to test
- tests/generate_har.py - Changed file name to Sample4 and created 50 requests.

## Stage 5: Add the llm.py script to contain the function to send to OpenAI, test_llm.py to verify the LLM is working, and finally add the LLM to the Langgraph display
- harbrain/graph.py - Added the LLM summary to Langgraph builder
- harbrain/llm.py - This contains the function to send the data to the OpenAI LLM as a network engineer
- tests/test_llm.py - This tests the llm.py script to validate that it was created correctly and to verify that the response and handling is correct
- .gitignore - Updated to add the .DS_Store value to prevent an accidental commit.
- images/llm_summary_error.png - To show the error that I was facing at the time switching laptop
- images/typo_analyis.py - To show the error I was facing due to incorrect naming of variable

## Stage 6: Cleanup README and correct links 
README.MD was not formatted correctly and image links were incorrect.

## Stage 6.1: Cleanup README image links
README.MD image links were still incorrect and needed corrections 

## Stage 7: Added Friction log section to README, Understanding the langsmith UI and SDK evaluation and testing
- images/select_interact.png - Shows that when I selected interact it caused confusion as I expected the turn that I chose to be selected
- images/select_trace.png - Shows that it does not switch to the expected/original trace 
- images/select_turn.png - Shows that I chose a turn before I switched to interace
- images/random_jump_failure.png - There was UI issue where when i selected to rerun in trace it would jump me to the failed turn 
- langsmith_dataset_testing/simple_test.jsonl - Contains a very basic test case to understand the structure of the file
- langsmith_dataset_testing/basic_har_test.jsonl - This contains 3 inputs to point to sample3.har and then asks 3 generic questions
- tests/create_basic_dataset.py - This script creates a basic dataset in the Langsmith UI using the SDK
- tests/evalauate_basic_with_sdk.py - This script will validate the dataset exists and then extracts the required examples and runs the testing.
- langsmith_dataset_testing/advanced_har_testing.jsonl - This contains 23 inputs and outputs that takes the sample5.har to test against
- tests/create_advanced_dataset.py - This script creates the advanced dataset in the Langsmith UI using the SDK
- tests/evaluate_advanced_with_sdk.py - This script will validate the dataset exists tand then extracts the required examples and runs the testing.
    - ![alt text](images/harbrain_advance_eval.png)

# Installing and getting langgraph working
1. Need to install python packages langgraph and langgraph-cli[inmem]

2. Then in the graph.py need to import the modules required for langgraph
    ```
    from langgraph.graph import StateGraph, START, END
    ```

3. Then we need to define the nodes and outline the different nodes, edges and the name of the graph that is referenced in the langgraph.json - example of adding a node and edge to the builder:
    - Note: the Start and End defines how the data moves (edge)
    ```
    builder = StateGraph(dict)

    builder.add_node("load_har", load_har_node)

    builder.add_edge(START, "load_har")
    builder.add_edge("load_har", "summary")
    builder.add_edge("summary", END)

    harbrain_graph = builder.compile()
    ``` 

 4. Then we will need to run the below command (Passing the --no-browser to prevent a tab opening each time it runs)
    ``` 
    langgraph dev --no-browser
    ``` 

5. Navigate to the URL:
    ``` 
    https://eu.smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
    ``` 

6. Next we are going to specify the input data into langgraph  
    ``` 
    {
        "har_path": "/Users/gethin.dibben/HARBrain/dataset/sample3.har"
    }
    ``` 

# Issues faced throughout this build code related building
1. During the build of the code - I specified the functions to use the @tool but I forgot the requirement to specify the docstring so I identified 2 different ways to specify
    1. use the in function doctstring """ """
    2. use the @tool(description="") to specify
    ```
    HARBrain % python3  tests/test_graph.py   
    Traceback (most recent call last):
    File "/Users/gethin.dibben/HARBrain/tests/test_graph.py", line 1, in <module>
        from harbrain.graph import (
        ...<4 lines>...
        )
    File "/Users/gethin.dibben/HARBrain/harbrain/graph.py", line 20, in <module>
        @tool
        ^^^^
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/convert.py", line 339, in tool
        return _create_tool_factory(name_or_callable.__name__)(name_or_callable)
            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/convert.py", line 284, in _tool_factory
        return StructuredTool.from_function(
            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
            func,
            ^^^^^
        ...<8 lines>...
            error_on_invalid_docstring=error_on_invalid_docstring,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        )
        ^
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/structured.py", line 228, in from_function
        raise ValueError(msg)
    ValueError: Function must have a docstring if description not provided.
    ```

2. Passed through the extracted output incorrectly a raw list to the .invoke() which was wrong and after scanning and reasearch found that I was not matching the parameters the function was expecting entries: list
    - Fixed Code Snippet:
        ```
        invoke({"entries": entries})
        ```
    - Error Message:
        ```
        HARBrain % python3  tests/test_graph.py
        Traceback (most recent call last):
        File "/Users/gethin.dibben/HARBrain/tests/test_graph.py", line 41, in <module>
            test_harbrain_graph()
            ~~~~~~~~~~~~~~~~~~~^^
        File "/Users/gethin.dibben/HARBrain/tests/test_graph.py", line 23, in test_harbrain_graph
            result = analysis_node(state)
        File "/Users/gethin.dibben/HARBrain/harbrain/graph.py", line 62, in analysis_node
            "latency": compute_latency.invoke(entries),
                    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 605, in invoke
            return self.run(tool_input, **kwargs)
                ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 931, in run
            raise error_to_raise
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 890, in run
            tool_args, tool_kwargs = self._to_args_and_kwargs(
                                    ~~~~~~~~~~~~~~~~~~~~~~~~^
                tool_input, tool_call_id
                ^^^^^^^^^^^^^^^^^^^^^^^^
            )
            ^
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 793, in _to_args_and_kwargs
            tool_input = self._parse_input(tool_input, tool_call_id)
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 672, in _parse_input
            result = input_args.model_validate(tool_input)
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/pydantic/main.py", line 716, in model_validate
            return cls.__pydantic_validator__.validate_python(
                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
                obj,
                ^^^^
            ...<5 lines>...
                by_name=by_name,
                ^^^^^^^^^^^^^^^^
            )
            ^
        pydantic_core._pydantic_core.ValidationError: 1 validation error for compute_latency
        Input should be a valid dictionary or instance of compute_latency [type=model_type, input_value=[{'url': 'https://api.exa...10, 'size_bytes': 3000}], input_type=list]
            For further information visit https://errors.pydantic.dev/2.12/v/model_type
        ```

3. This was more of a prevention of having to do a repetitve task of creating HAR files and needed to build slightly more complex 
    - Found a way to automate the creation of the generation to run locally to build them quicker and follow a format for good testing

4. Implementing langgraph.json schema missed the .py from specification
    - This was fixed by adding .py in the JSON
    - Fixed code:
        ```
        {
        "dependencies": ["."],
        "graphs": {
            "harbrain": "harbrain/graph.py:harbrain_graph"
        },
        "env": ".env"
        }
        ```
    - Error Message:
        ```
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_api/graph.py", line 420, in collect_graphs_from_env
            graph = await run_in_executor(None, _graph_from_spec, spec)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_api/utils/config.py", line 145, in run_in_executor
            return await asyncio.get_running_loop().run_in_executor(
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            ...<2 lines>...
            )
            ^
        File "/Users/gethin.dibben/.brew/Cellar/python@3.13/3.13.7/Frameworks/Python.framework/Versions/3.13/lib/python3.13/concurrent/futures/thread.py", line 59, in run
            result = self.fn(*self.args, **self.kwargs)
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_api/utils/config.py", line 136, in wrapper
            return func(*args, **kwargs)
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_api/graph.py", line 466, in _graph_from_spec
            raise ValueError(f"Could not find python file for graph: {spec}")
        ValueError: Could not find python file for graph: GraphSpec(id='harbrain', path='harbrain/graph', module=None, variable='harbrain_graph', config={}, description=None)

        The above exception was the direct cause of the following exception:

        Traceback (most recent call last):
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/starlette/routing.py", line 694, in lifespan
            async with self.lifespan_context(app) as maybe_state:
                    ~~~~~~~~~~~~~~~~~~~~~^^^^^
        File "/Users/gethin.dibben/.brew/Cellar/python@3.13/3.13.7/Frameworks/Python.framework/Versions/3.13/lib/python3.13/contextlib.py", line 214, in __aenter__
            return await anext(self.gen)
                ^^^^^^^^^^^^^^^^^^^^^
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_runtime_inmem/lifespan.py", line 106, in lifespan
            await graph.collect_graphs_from_env(True)
        File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langgraph_api/graph.py", line 422, in collect_graphs_from_env
            raise GraphLoadError(spec, exc) from exc
        langgraph_api.utils.errors.GraphLoadError: Failed to load graph 'harbrain' from harbrain/graph: Could not find python file for graph: GraphSpec(id='harbrain', path='harbrain/graph', module=None, variable='harbrain_graph', config={}, description=None)
        ```

5. When navigating to the URL permission errors there was an error with permissions to access local network in browser
    ```
    https://eu.smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
    ```
    Error Message:
    ```
    Failed to initialize Studio
    Please verify if the API server is running or accessible from the browser.

    TypeError: Failed to fetch
    ```

6. Missing import domain and endpoint function
    ``` 
    Traceback (most recent call last):
    File "/Users/gethin.dibben/HARBrain/tests/test_graph.py", line 41, in <module>
        test_harbrain_graph()
        ~~~~~~~~~~~~~~~~~~~^^
    File "/Users/gethin.dibben/HARBrain/tests/test_graph.py", line 23, in test_harbrain_graph
        result = analysis_node(state)
    File "/Users/gethin.dibben/HARBrain/harbrain/graph.py", line 90, in analysis_node
        "by_domain": group_entries_by_domain.invoke({"entries": entries}),
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 605, in invoke
        return self.run(tool_input, **kwargs)
            ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 931, in run
        raise error_to_raise
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/base.py", line 897, in run
        response = context.run(self._run, *tool_args, **tool_kwargs)
    File "/Users/gethin.dibben/HARBrain/venv/lib/python3.13/site-packages/langchain_core/tools/structured.py", line 93, in _run
        return self.func(*args, **kwargs)
            ~~~~~~~~~^^^^^^^^^^^^^^^^^
    File "/Users/gethin.dibben/HARBrain/harbrain/graph.py", line 58, in group_entries_by_domain
        return group_by_domain(entries)
            ^^^^^^^^^^^^^^^
    NameError: name 'group_by_domain' is not defined
    ```

7. Existing process running for the Langgraph due to the process not getting terminated
    - Fix by finding the running process and killing
    ```
    lsof -i :2024 | grep -i Python
    COMMAND     PID          USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
    Python    40904 gethin.dibben    4u  IPv4 0x98eaa6e661d7c6fe      0t0  TCP localhost:xinuexpansion4 (LISTEN)
    Python    40906 gethin.dibben    4u  IPv4 0x98eaa6e661d7c6fe      0t0  TCP localhost:xinuexpansion4 (LISTEN)

    kill -9 40904 40906
    [1]  + killed     langgraph dev --no-browser
    ```
    - Error 
    ```
    langgraph dev --no-browser
    INFO:langgraph_api.cli:

            Welcome to

    ╦  ┌─┐┌┐┌┌─┐╔═╗┬─┐┌─┐┌─┐┬ ┬
    ║  ├─┤││││ ┬║ ╦├┬┘├─┤├─┘├─┤
    ╩═╝┴ ┴┘└┘└─┘╚═╝┴└─┴ ┴┴  ┴ ┴

    - 🚀 API: http://127.0.0.1:2024
    - 🎨 Studio UI: https://eu.smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
    - 📚 API Docs: http://127.0.0.1:2024/docs

    This in-memory server is designed for development and testing.
    For production use, please use LangSmith Deployment.


    2025-12-07T09:03:30.624180Z [error    ] [Errno 48] Address already in use [uvicorn.error] api_variant=local_dev langgraph_api_version=0.5.32 thread_name=MainThread
    ```

8. After trying to run a test run of the implementation of llm.py in langgraph
    - To fix this I had to pass the analysis state values back because the state was getting overwritten and was only returning the llm_summary and the value was then getting overwritten.  
    From this:
        ```
        return {"llm_summary": result.content}
        ```
        To this
        ```
        return {"llm_summary": result.content, "analysis": state["analysis"]}
        ```
    - Langgraph UI Error:  
    ![alt text](images/llm_summary_error.png)


9. Ran into an issue with the data not being passed through to LLM where analysis was always null, after looking into the HARGraph Raw Input I saw that i typod the value "analsysis".  
    Raw Output:
    ```
    analysis: null
    llm_summary: "Error: Missing analysis or summary data"
    ```
    Langgraph UI:  
    ![alt text](images/typo_analysis.png)
    Problem code in graph.py:
    ```
    return {"summary": summary, "analsysis": state["analysis"]}
    ```
    Corrected code in graph.py
    ```
    return {"summary": summary, "analysis": state["analysis"]}
    ```

# Friction log
1. During the Langgraph UI testing there was a UX issue that caused a bit of confusion with how the UI would not drop down (this was due to there being no data but it was misleading at first because it would show drop down but it does not actually dropdown anything) - Could be improved to either show a different colour i.e colour code the run time status (Green Completed, Red Failed, Orange/Yellow No Input Data)
```
{"LANGGRAPH_API_URL":"http://127.0.0.1:2024","LANGSMITH_ENDPOINT":"https://eu.api.smith.langchain.com","LANGSMITH_LANGGRAPH_API_VARIANT":"local_dev","LANGSMITH_PROJECT":"harbrain-evaluation","LANGSMITH_TRACING_V2":"true","assistant_id":"a4723748-820d-564d-b506-782d05a7949f","checkpoint_id":"1f0d34f2-c119-63ec-800c-0dd4ced5f625","created_by":"system","from_studio":true,"graph_id":"harbrain","langgraph_api_url":"http://127.0.0.1:2024","langgraph_api_version":"0.5.32","langgraph_host":"self-hosted","langgraph_plan":"developer","langgraph_request_id":"fc83d6db-66ff-4332-bf2e-b16752be69a2","langgraph_version":"1.0.4","ls_run_depth":0,"run_attempt":1,"run_id":"019af824-accc-7c31-877f-5c371503eaf2","thread_id":"754f5e4f-5eb1-4bff-a6b8-d10b13f1ee86","user_id":""}
```

2. During testing the langgraph UI there was an issue with rerunning the test data that each time it would jump to a differnt failure turn
    - Unable to reproduce specific scenarios for this but if I was testing a failed case and selected the Trace it would always jump me to the same turn failure not the one I just ran
    - ![alt text](images/typo_analysis.png)

3. There was confusion caused that selecting a Turn and then selecting Interact it would not put you to the interaction that you would expect to see
    - Select a Turn - In the screenshot I selected a turn that failed due to keyerror (Mentioned number 8)
        - ![alt text](images/select_turn.png)
    - Select Interact - In the screenshot I selected Interact and the following displayed I was expecting to see the information related to the turn I was selecting
        - ![alt text](images/select_interact.png)
    - Select back to Trace - now it jumps me back to turn 1 even though I was on turn 22 (I believe)
        - ![alt text](images/select_trace.png)
from harbrain.graph import (
    load_har_node,
    extract_entries_node,
    analysis_node,
    summary_node,
)

def test_harbrain_graph():
    # Step 1: minimal initial state
    state = {"har_path": "dataset/sample4.har"}

    # Step 2: load HAR
    result = load_har_node(state)
    state.update(result)
    assert "har_json" in state, "HAR JSON not loaded"

    # Step 3: extract entries
    result = extract_entries_node(state)
    state.update(result)
    assert "entries" in state and len(state["entries"]) > 0, "Entries extraction failed"

    # Step 4: perform analysis
    result = analysis_node(state)
    state.update(result)
    assert "analysis" in state, "Analysis node failed"
    assert "latency" in state["analysis"], "Latency stats missing"
    assert "errors" in state["analysis"], "Error stats missing"

    # Step 5: generate summary
    result = summary_node(state)
    state.update(result)
    assert "summary" in state, "Summary node failed"

    # Optional: print summary for visual check
    print("\n=== HARBrain Summary ===")
    print(state["summary"])


# Run test if executed directly
if __name__ == "__main__":
    test_harbrain_graph()
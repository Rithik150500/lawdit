"""
Testing and Usage Guide for Legal Risk Analysis System

This guide explains how to use the legal risk analysis agent and provides
examples of different ways to interact with it.
"""

# ============================================================================
# BASIC USAGE
# ============================================================================

# The simplest way to use the agent is to call run_legal_risk_analysis()
# with your Data Room Index:

from legal_risk_analysis_agent import run_legal_risk_analysis, legal_risk_agent

# Example 1: Basic usage with the example data room
def example_basic_usage():
    """Demonstrate basic usage with example data room."""
    data_room_index = """
    # Data Room Index
    
    ## Contracts
    - DOC-101: Customer Agreement - Summary: Major customer contract...
    - DOC-102: Supplier Agreement - Summary: Critical supplier relationship...
    
    ## Regulatory
    - DOC-201: Licenses - Summary: Business licenses and permits...
    """
    
    result = run_legal_risk_analysis(data_room_index)
    print(result["messages"][-1].content)


# ============================================================================
# ADVANCED USAGE: STEP-BY-STEP INTERACTION
# ============================================================================

# You can also interact with the agent in a more granular way:

def example_step_by_step_interaction():
    """Demonstrate step-by-step interaction for more control."""
    
    # Step 1: Provide the data room index
    initial_message = {
        "role": "user",
        "content": """Here is the Data Room Index:
        
        [Your data room index here]
        
        Please begin by reviewing the index and creating an analysis strategy.
        What documents do you think are most critical to review?"""
    }
    
    result = legal_risk_agent.invoke({"messages": [initial_message]})
    print("Agent's strategy:", result["messages"][-1].content)
    
    # Step 2: You can provide additional guidance
    follow_up = {
        "role": "user",
        "content": """That sounds good. Please proceed with the contract analysis first,
        as we're particularly concerned about customer concentration risk and 
        liability exposure."""
    }
    
    result = legal_risk_agent.invoke({
        "messages": result["messages"] + [follow_up]
    })
    print("Agent's response:", result["messages"][-1].content)


# ============================================================================
# FOCUSED ANALYSIS
# ============================================================================

# You can ask the agent to focus on specific areas:

def example_focused_analysis():
    """Demonstrate requesting focused analysis on specific risks."""
    
    message = {
        "role": "user",
        "content": """Please conduct a focused analysis on regulatory compliance risks only.
        
        Data Room Index:
        [Your index here]
        
        Specifically examine:
        1. Current licensing status and any gaps
        2. Data privacy compliance (GDPR, CCPA)
        3. Industry-specific regulatory matters
        4. Evidence of any violations or investigations
        
        Provide a summary of regulatory risks without creating the full deliverables."""
    }
    
    result = legal_risk_agent.invoke({"messages": [message]})
    print(result["messages"][-1].content)


# ============================================================================
# INTEGRATING WITH YOUR DATA ROOM SYSTEM
# ============================================================================

# To integrate with your actual data room, replace the mock implementations
# in the tool functions with real API calls:

def integrate_with_real_data_room():
    """Example of how to integrate with a real data room system."""
    
    # Replace the mock get_document function with something like:
    """
    @tool
    def get_document(doc_id: str) -> str:
        import requests
        
        response = requests.get(
            f"https://your-data-room-api.com/documents/{doc_id}/summary",
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        
        if response.status_code == 200:
            return response.json()["summary"]
        else:
            return f"Error: Could not retrieve document {doc_id}"
    """
    
    # Similarly for get_document_pages:
    """
    @tool
    def get_document_pages(doc_id: str, page_nums: List[int]) -> str:
        import requests
        import base64
        
        response = requests.post(
            f"https://your-data-room-api.com/documents/{doc_id}/pages",
            json={"page_numbers": page_nums},
            headers={"Authorization": f"Bearer {API_KEY}"}
        )
        
        if response.status_code == 200:
            pages_data = response.json()
            # Format the page images and return
            return format_page_response(pages_data)
        else:
            return f"Error: Could not retrieve pages"
    """


# ============================================================================
# HANDLING LARGE DATA ROOMS
# ============================================================================

# For very large data rooms, you might want to batch the analysis:

def example_large_data_room_strategy():
    """Strategy for handling very large data rooms."""
    
    # Approach 1: Analyze in phases
    phase1_message = {
        "role": "user",
        "content": """This is Phase 1 of analysis. Focus on highest-priority documents:
        
        ## Critical Contracts (Phase 1)
        - Top 5 customer contracts representing 60% of revenue
        - Material supplier contracts
        - Key partnership agreements
        
        Please analyze these first and save your findings. We'll proceed with
        regulatory and litigation documents in Phase 2."""
    }
    
    # Approach 2: Parallel analysis with multiple agent instances
    # Create separate agent instances for different categories and combine results


# ============================================================================
# CUSTOMIZING THE SYSTEM
# ============================================================================

# You can customize the system for specific industries or risk focuses:

def example_industry_specific_customization():
    """Example of customizing for healthcare industry."""
    
    # Add healthcare-specific tools
    @tool
    def check_hipaa_compliance(doc_id: str) -> str:
        """Check document for HIPAA compliance issues."""
        # Implementation specific to healthcare
        pass
    
    # Create a healthcare-specific subagent
    healthcare_compliance_subagent = {
        "name": "healthcare-compliance-specialist",
        "description": "Specialized in healthcare regulatory compliance",
        "system_prompt": """You are a healthcare compliance expert specializing in
        HIPAA, FDA regulations, and healthcare-specific legal risks...""",
        "tools": [check_hipaa_compliance],
        "model": "claude-sonnet-4-5-20250929",
    }
    
    # Create a customized agent
    healthcare_legal_agent = create_deep_agent(
        model="claude-sonnet-4-5-20250929",
        system_prompt="""[Modified system prompt emphasizing healthcare risks]""",
        backend=make_backend,
        subagents=[document_analyst_subagent, healthcare_compliance_subagent, deliverable_creator_subagent],
        tools=[internet_search, web_fetch, check_hipaa_compliance],
    )


# ============================================================================
# TESTING STRATEGY
# ============================================================================

def test_components():
    """Test individual components before full integration."""
    
    # Test 1: Verify tools work
    print("Testing get_document tool...")
    result = get_document("DOC-001")
    print(f"Tool result: {result[:200]}...")
    
    # Test 2: Test document analyst subagent independently
    print("\nTesting document analyst subagent...")
    test_analysis_task = """Analyze document DOC-101. Focus on identifying
    contractual risks including liability exposure and termination provisions."""
    
    # Test 3: Test deliverable creator with sample data
    print("\nTesting deliverable creator...")
    # First create some sample findings files, then test deliverable creation
    
    # Test 4: Full end-to-end test with small data room
    print("\nRunning end-to-end test...")
    small_data_room = """
    # Test Data Room
    - DOC-001: Test Document - Summary: Test summary...
    """
    result = run_legal_risk_analysis(small_data_room)
    assert "messages" in result
    print("End-to-end test passed!")


# ============================================================================
# MONITORING AND DEBUGGING
# ============================================================================

def example_monitoring():
    """Examples of how to monitor and debug the agent's work."""
    
    # Enable verbose output
    result = legal_risk_agent.invoke(
        {"messages": [{"role": "user", "content": "Analyze this data room..."}]},
        config={"configurable": {"verbose": True}}
    )
    
    # Inspect intermediate states
    print("Messages exchanged:")
    for i, msg in enumerate(result["messages"]):
        print(f"\n{i}. Role: {msg.role}")
        if hasattr(msg, 'content'):
            print(f"   Content: {msg.content[:200]}...")
        if hasattr(msg, 'tool_calls'):
            print(f"   Tool calls: {msg.tool_calls}")
    
    # Check what files were created
    # (In practice, you'd inspect the agent's state or filesystem)
    print("\nFiles created during analysis:")
    # List files in /analysis/ directory


if __name__ == "__main__":
    print("Legal Risk Analysis System - Usage Examples")
    print("=" * 70)
    
    # Run a simple test
    print("\n1. Basic Usage Test")
    print("-" * 70)
    example_basic_usage()
    
    print("\n2. Component Testing")
    print("-" * 70)
    test_components()

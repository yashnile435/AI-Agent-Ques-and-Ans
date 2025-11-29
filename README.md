# Agentic AI Question-Answer Helper

This project implements an Agentic AI system using LangGraph, LangChain, and FastAPI. It routes user queries to either a specific "Search Tool" for factual university data or uses the LLM's general knowledge for conversational queries.

## Architecture

The system uses a **StateGraph** with the following flow:
1.  **User Input**: Received via the FastAPI endpoint.
2.  **Agent (LLM)**: Decides whether to answer directly or use a tool.
3.  **Decision**:
    *   If the query is about exams, library hours, or registrar email, the agent calls the `lookup_info` tool.
    *   Otherwise, it generates a response using its general knowledge.
4.  **Tool Execution**: If selected, the tool queries the internal `INFO_DB`.
5.  **Response**: The final answer is returned to the user.

Context is maintained using a `thread_id` and `MemorySaver`.

## Usage

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set API Key**:
    Edit `.env` and add your Groq API key:
    ```
    GROQ_API_KEY="your_api_key_here"
    ```

3.  **Run the Server**:
    ```bash
    uvicorn main:app --reload
    ```

## Example Queries

*   **Factual Query**: "When are exams?"
    *   *Triggers `lookup_info` tool.*
*   **Chat Query**: "Hi, how are you?"
    *   *Answered by LLM directly.*

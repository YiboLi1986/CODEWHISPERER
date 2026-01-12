# Three Retrieval Modes

## Mode A: Query-Based Retrieval

1. **User provides a query.**
2. **Generate related queries** based on the user's query, README documentation, and the repository directory.
   - If the directory is too large, split it into hierarchical layers.
   - First, determine the relevant layer.
   - Then, refine the search by identifying specific functions.
3. **Identify initial functions** that can help answer the related queries.
4. **Trace function calls** to collect the chain of called functions for each initial function.
5. **Input the relevant function codes into an LLM** to generate responses based on the query.

## Mode B: Function Embedding-Based Retrieval

1. **Generate function descriptions:**
   - For each raw function in the repository, use `deepseek-coder-v2` to generate a natural language description.
2. **Generate function embeddings:**
   - Use `nomic-embed-text` to generate embeddings for each function’s description.
3. **Parse the README** and extract related queries from the user's query.
4. **Generate query embeddings** and find the most relevant function by comparing embeddings.
5. **Trace function calls** to collect the chain of called functions related to the retrieved functions.
6. **Input the relevant function codes into an LLM** to generate responses based on the query.

## Mode C: Function-Only Autonomous Exploration

1. **No README and no user query input.**
2. **For each raw function:**
   - Identify the functions it calls and collect all related functions along with their descriptions.
3. **Analyze function chains:**
   - Input function codes into an LLM to extract the key algorithms used in the function chain.
4. **Generate new queries** based on the identified algorithms.
5. **Generate function descriptions:**
   - For each raw function, use `deepseek-coder-v2` to create a natural language description.
6. **Generate function embeddings:**
   - Use `nomic-embed-text` to generate embeddings for each function’s description.
7. **Retrieve relevant functions**:
   - For each newly generated query, find the most related function by comparing embeddings.
8. **Trace function calls** and collect relevant function chains.
9. **Input the function codes into an LLM** to generate responses for each query.

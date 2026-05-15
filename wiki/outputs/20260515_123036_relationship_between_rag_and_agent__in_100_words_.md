---
question: "relationship between RAG and agent (in 100 words)"
date: "2026-05-15"
---

# Q: relationship between RAG and agent (in 100 words)

## Answer

**RAG (Retrieval-Augmented Generation) and agents have a dependency relationship: RAG provides the external knowledge retrieval mechanism that enables agents to overcome LLM context window limitations and access persistent, long-term memory.**

### The Relationship

**RAG as agent infrastructure:** Autonomous LLM agents use RAG's vector store architecture to implement "long-term memory." While the agent's LLM context window serves as "short-term memory" (in-context learning), RAG enables access to information that would never fit in that limited space—documents, historical interactions, domain knowledge bases.

**Agents as RAG orchestrators:** Conversely, agents can manage complex RAG workflows. Research systems like ChemCrow demonstrate agents that decide *when* to query external knowledge bases, which documents to retrieve, and how to synthesize retrieved information with reasoning steps—turning simple retrieval into intelligent, multi-step knowledge work.

**Architectural pattern:** The combination appears in production systems as agents with tool-calling capabilities where "retrieval" is one available tool alongside web search, code execution, or API calls.

## Key Takeaways
- RAG provides memory infrastructure agents need to work beyond context limits
- Agents add decision-making on *when* and *how* to retrieve knowledge
- Together they enable systems like AutoGPT that maintain persistent memory across multi-step workflows
- The vector store (MIPS algorithms) is the technical foundation both rely on

## Sources Used
[[rag]], [[llm_agents]], [[vector_databases]], [[vector_stores]]
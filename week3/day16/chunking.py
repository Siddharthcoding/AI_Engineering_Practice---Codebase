from langchain_text_splitters import (
    CharacterTextSplitter, RecursiveCharacterTextSplitter
)

text = """
Oracle AI Vector Search is built directly into Oracle AI Database. Vector embeddings are stored alongside relational, JSON, and other enterprise data inside the database, enabling similarity search, hybrid SQL queries, and analytical workloads to run within a single converged data platform. This eliminates the need to copy data into a separate vector store, reduces cross-system round trips, and enables organizations combine semantic search with trusted business data using SQL .

That same converged foundation is what makes Oracle AI Database especially powerful for enterprise agents. It supports vectors, JSON, relational, graph, and spatial data in a single engine, whether deployed on-premises, on OCI, or across multicloud environments. Agents can access the full richness of the enterprise data model where it already lives, while Oracle’s security, governance, and performance controls help ensure consistent behavior across environments.

On Exadata, Oracle AI Vector Search runs even faster with AI Smart Scan, which pushes vector distance calculations and top-K search processing down to the storage tier. Offloading this work to Exadata storage servers cuts data movement, reduces query latency, and increases throughput for large-scale semantic search. Paired with Exadata RDMA Memory (XRMEM) and Smart Flash Cache, the architecture delivers high-speed parallel vector search across massive datasets while freeing database server resources for other workloads. The result is a faster, more scalable foundation for enterprise AI applications and RAG pipelines with retrieval happening right where the data lives.
"""

fixed = CharacterTextSplitter(
    separator = "",
    chunk_size = 100,
    chunk_overlap = 0
)

print("\n========== FIXED SIZE ==========")

for i, chunk in enumerate(fixed.split_text(text), 1):
    print(f"\nChunk {i}:")
    print(chunk)
    print("-------------------")

paragraph = CharacterTextSplitter(
    separator = "\n\n",
    chunk_size = 100,
    chunk_overlap = 0
)

print("\n========== PARAGRAPH ==========")

for i, chunk in enumerate(paragraph.split_text(text), 1):
    print(f"\nChunk {i}:")
    print(chunk)
    print("-------------------")

recursive = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 20
)

print("\n========== RECURSIVE ==========")

for i, chunk in enumerate(recursive.split_text(text), 1):
    print(f"\nChunk {i}:")
    print(chunk)
    print("-------------------")
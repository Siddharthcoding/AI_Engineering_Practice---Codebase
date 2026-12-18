import os
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

client = QdrantClient(
    url = QDRANT_URL,
    api_key = QDRANT_API_KEY
)

print("Connected to Qdrant cloud !")

COLLECTION_NAME = "knowldege"
EMBEDDING_SIZE = 384

if client.collection_exists(COLLECTION_NAME):
    print(f"Deleting existing collection:  {COLLECTION_NAME}")
    client.delete_collection(COLLECTION_NAME)

client.create_collection(
    collection_name = COLLECTION_NAME,
    vectors_config = VectorParams(
        size = EMBEDDING_SIZE,
        distance = Distance.COSINE
    )
)

print(f"Created collection: {COLLECTION_NAME}")
print(f"Vector size: {EMBEDDING_SIZE}")
print("Distance: COSINE")

with open("knowledge.txt", "r", encoding="utf-8") as f:
    documents = [
        line.strip()
        for line in f 
        if line.strip()
    ]

print(f"Loaded {len(documents)} documents")

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(documents)

print(f"Generated {len(embeddings)} embeddings")
print(f"Embedding size: {len(embeddings[0])}")

points = []

for i, embedding in enumerate(embeddings):
    point = PointStruct(
        id = i+1,
        vector = embedding.tolist(),
        payload = {
            "text": documents[i]
        }
    )

    points.append(point)

client.upsert(
    collection_name = COLLECTION_NAME,
    points = points
)

print(f"Uploaded {len(points)} documents to Qdrant")

def search(query, top_k = 3):
    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name = COLLECTION_NAME,
        query = query_vector,
        limit = top_k,
        with_payload = True
    ).points

    return results

query = "How many vacation days do I get ?"

results = search(query, top_k=3)

print("\n Search results:")
for result in results:
    print(f"Score: {result.score:.3f}")
    print(result.payload["text"])
    print()

groq_client = Groq(api_key = GROQ_API_KEY)
groq_model = "openai/gpt-oss-120b"

def ask_llm(question, context):
    prompt = f"""
    Answer the following using only the information provided below:
    
    Context:
    {context}

    Question:
    {question}

    If the answer is not provided in the context, say:
    "I don't know based on provided information"
    """

    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]

    response = groq_client.chat.completions.create(model = groq_model, messages = messages)
    answer = response.choices[0].message.content

    return answer

question = "How many vacation days do I get ?" 

results = search(question, top_k=3)

context = "\n".join(
    result.payload["text"]
    for result in results
)

answer = ask_llm(question, context)

print("\n Final Answer:")
print(answer)
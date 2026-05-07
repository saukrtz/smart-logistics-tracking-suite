import os
from groq import Groq

def generate_tdd():
    # API Key setup from environment
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    client = Groq(api_key=api_key)

    prompt = """
    Create a professional Technical Design Document (TDD) for a 'Smart Logistics Tracking Platform' microservice.
    
    As a Senior Solution Architect, include the following detailed sections:
    
    1. Architecture Overview: Describe a Medallion Architecture (Bronze, Silver, Gold layers).
       - Bronze: Raw tracking telemetry ingestion.
       - Silver: Cleaned and filtered tracking events.
       - Gold: Aggregated business metrics (e.g., delivery performance, delay hotspots).
    
    2. Components:
       - Ingestion Layer (API/Kafka)
       - Processing Layer (Python/Spark)
       - Storage Layer (Snowflake/Delta Lake)
    
    3. API Design: Define key REST endpoints with request/response schemas.
    
    4. Database Design: 
       - Propose a Snowflake Schema for the Gold layer.
       - Define Fact tables (fact_tracking_events) and Dimension tables (dim_shipments, dim_locations, dim_carriers).
    
    5. Deployment Architecture:
       - Containerization with Docker.
       - Orchestration with Kubernetes (Pods, Services, Ingress).
    
    6. Security Considerations:
       - Authentication (JWT/OAuth2).
       - Data encryption at rest and in transit.
       - Role-Based Access Control (RBAC).
    
    7. Scalability & Reliability:
       - Horizontal Pod Autoscaling (HPA).
       - Idempotent pipeline design to handle retries without data duplication.
       - Circuit Breaker pattern for external API calls.

    Style: High-level technical document, structured, using clear Markdown headings and lists.
    """

    print("Sending request to Groq (Llama 3.1 8B) for TDD...")
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )

    tdd_content = chat_completion.choices[0].message.content
    
    output_path = "tracking-service/TDD.md"
    with open(output_path, "w") as f:
        f.write(tdd_content)
    
    print(f"Technical Design Document (TDD.md) successfully generated at {output_path}")

if __name__ == "__main__":
    generate_tdd()

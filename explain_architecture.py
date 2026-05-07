import os
from groq import Groq

def explain_architecture():
    # API Key setup from environment
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    client = Groq(api_key=api_key)

    prompt = """
    Act as a Senior Data Architect explaining the 'Smart Logistics Tracking Platform' to a new engineering hire.
    
    Provide a detailed, conversational, and pedagogical explanation of the architecture. Include:
    
    1. The Medallion Paradigm: Why we use Bronze (Raw), Silver (Cleaned), and Gold (Business-Ready) layers for tracking data.
    2. Data Flow: How a GPS ping from a truck travels from the API through Kafka to Snowflake.
    3. The 'Why' behind Snowflake Schema: Why we chose a Snowflake schema (normalized dimensions) for our analytical Gold layer—mentioning storage efficiency and ease of maintenance for logistics entities.
    4. Idempotency & Reliability: Explain how we ensure that if a tracking update is sent twice, it doesn't corrupt our metrics.
    5. Scalability: How Kubernetes and Kafka help us handle millions of shipments during peak seasons like Black Friday.
    
    Style: Professional, welcoming, clear, and insightful. Use Markdown for structure.
    """

    print("Sending request to Groq (Llama 3.1 8B) for Architecture Explanation...")
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )

    explanation_content = chat_completion.choices[0].message.content
    
    output_path = "tracking-service/architecture_notes.md"
    with open(output_path, "w") as f:
        f.write(explanation_content)
    
    print(f"Architecture Explanation notes successfully generated at {output_path}")

if __name__ == "__main__":
    explain_architecture()

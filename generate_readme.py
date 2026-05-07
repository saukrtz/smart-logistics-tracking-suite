import os
from groq import Groq

def generate_readme():
    # API Key setup from environment
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    client = Groq(api_key=api_key)

    prompt = """
    Generate a professional README.md for a Python microservice project called 'Smart Logistics Tracking Platform'.
    
    The project structure is:
    tracking-service/
    ├── app.py
    ├── tracking/
    ├── database/
    ├── Dockerfile
    ├── requirements.txt
    └── kubernetes/

    Include the following sections:
    1. Project Overview: Explain the purpose of the Smart Logistics Tracking Platform.
    2. Features: Real-time tracking, microservice architecture, etc.
    3. Setup Instructions: How to run locally (pip install, python app.py).
    4. API Endpoints: Define hypothetical endpoints like /track/{id}, /update-status.
    5. Docker Deployment: Instructions for building and running the container.
    6. Kubernetes Deployment: Instructions for deploying to a K8s cluster.
    7. Troubleshooting: Common issues and fixes.
    8. Architecture Summary: High-level overview of the components.

    Style: Professional, concise, and structured with Markdown.
    """

    print("Sending request to Groq (Llama 3.1 8B)...")
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )

    readme_content = chat_completion.choices[0].message.content
    
    output_path = "tracking-service/README.md"
    with open(output_path, "w") as f:
        f.write(readme_content)
    
    print(f"README.md successfully generated at {output_path}")

if __name__ == "__main__":
    generate_readme()

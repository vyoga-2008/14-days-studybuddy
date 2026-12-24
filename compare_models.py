
import time
from llm import get_llm

prompt = """
Explain the difference between Artificial Intelligence,
Machine Learning, and Deep Learning.
Give one simple real-world example of each.
"""

models = [
    ("Groq Large", "groq", "openai/gpt-oss-120b"),
    ("Groq Small", "groq", "openai/gpt-oss-20b"),
    ("Ollama Local", "ollama", "llama3.2:1b")
]

for name, provider, model_name in models:
    print("\n" + "=" * 50)
    print("Model:", name)
    
    try:
        llm = get_llm(provider=provider, model=model_name)

        start_time = time.perf_counter()
        response = llm.invoke(prompt)
        end_time = time.perf_counter()

        response_time = end_time - start_time

        print("Response:")
        print(response.content)
        print(f"\nResponse Time: {response_time:.2f} seconds")

    except Exception as error:
        print("Error:", error)

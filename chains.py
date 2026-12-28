from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from llm import get_llm

llm = get_llm()

# Step 1: Create Prompt Template
explain = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

# Step 2: Create Explain Chain
explain_chain = explain | llm | StrOutputParser()

# Step 3: Test the Explain Chain
result = explain_chain.invoke({
    "level": "school",
    "topic": "embeddings"
})

print(result)

points = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points
    | llm
    | StrOutputParser()
)
result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print("\nRevision Points:")
print(result)
print("\n--- STUDY CHAIN ---")

result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print(result)
print("\n--- BATCH EXECUTION ---")

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"}
]

for result in study_chain.batch(topics):
    print(result)
    print("---")
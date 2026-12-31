
from studybuddy.rag import ask_question


# =====================================
# 1. DEFINE TEST QUESTIONS
# =====================================

test_cases = [

    {
        "question": "Define an AI agent and explain how it works.",
        "expected": "answerable",
        "keywords": ["agent", "model"]
    },

    {
        "question": "What are the core components of an AI agent?",
        "expected": "answerable",
        "keywords": ["model", "tools"]
    },

    {
        "question": "What is the purpose of orchestration in AI agents?",
        "expected": "answerable",
        "keywords": ["orchestration", "tools"]
    },

    {
        "question": "What is Retrieval-Augmented Generation (RAG)?",
        "expected": "answerable",
        "keywords": ["retrieval", "context"]
    },

    {
        "question": "What is the Agent Development Kit (ADK)?",
        "expected": "answerable",
        "keywords": ["SDK", "agent"]
    },

    {
        "question": "What is the capital of Japan?",
        "expected": "unanswerable",
        "keywords": []
    },

    {
        "question": "Who won the FIFA World Cup in 1998?",
        "expected": "unanswerable",
        "keywords": []
    }
]


# =====================================
# 2. INITIALIZE TEST COUNTERS
# =====================================

total_tests = len(test_cases)

passed = 0
failed = 0


# =====================================
# 3. RUN EVALUATION
# =====================================

print("\n" + "=" * 60)
print("          STUDYBUDDY RAG EVALUATION")
print("=" * 60)


for index, test in enumerate(test_cases, start=1):

    question = test["question"]
    expected = test["expected"]
    keywords = test["keywords"]

    print("\n" + "-" * 60)
    print(f"TEST {index}/{total_tests}")
    print("-" * 60)

    print("QUESTION:", question)

    # Ask the RAG system
    answer, sources = ask_question(question)

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")

    if sources:
        for source in sources:
            print("-", source)
    else:
        print("No supporting sources displayed.")

    # =================================
    # 4. CHECK TEST RESULT
    # =================================

    is_refusal = (
        answer.strip().lower()
        == "i don't know from these notes."
    )

    if expected == "answerable":

        matched_keywords = [
            keyword
            for keyword in keywords
            if keyword.lower() in answer.lower()
        ]

        keyword_score = len(matched_keywords)

        # Basic answerability and relevance check
        if (
            not is_refusal
            and sources
            and keyword_score >= 1
        ):
            print("\nRESULT: PASS")
            passed += 1

        else:
            print("\nRESULT: FAIL")
            failed += 1

        print(
            f"Keyword coverage: "
            f"{keyword_score}/{len(keywords)}"
        )

    else:

        if is_refusal and not sources:

            print("\nRESULT: PASS")
            passed += 1

        else:

            print("\nRESULT: FAIL")
            failed += 1


# =====================================
# 5. FINAL EVALUATION REPORT
# =====================================

print("\n" + "=" * 60)
print("             FINAL EVALUATION REPORT")
print("=" * 60)

print("Total tests :", total_tests)
print("Passed      :", passed)
print("Failed      :", failed)

accuracy = (passed / total_tests) * 100

print(f"Pass rate   : {accuracy:.2f}%")

if failed == 0:
    print("\nAll evaluation checks passed!")

else:
    print("\nSome evaluation checks failed.")

print("=" * 60)

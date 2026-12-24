# Day 3 – LLM Model Comparison

## Objective
Compare cloud-based models using Groq with a
locally running model using Ollama.

## Models Tested
1. GPT-OSS 120B – Groq
2. GPT-OSS 20B – Groq
3. Llama 3.2 1B – Ollama

## Experiment
All three models received the same prompt:

Explain the difference between Artificial Intelligence,
Machine Learning, and Deep Learning.
Give one simple real-world example of each.

## Response Time

- Groq Large: 2.42 seconds
- Groq Small: 1.21 seconds
- Ollama Local: 22.48 seconds

## Quality Evaluation

- Groq Large: 5/5
- Groq Small: 5/5
- Ollama Local: 4/5

## Observations

Groq Small was the fastest in this experiment.

Groq Large provided a detailed and structured response.

Ollama generated a useful explanation but took
more time than the cloud models.

## Learning Outcomes

- Understood open-weight and closed models.
- Learned the difference between local and cloud models.
- Installed and tested Ollama.
- Integrated Groq and Ollama using LangChain.
- Created a model comparison program.
- Measured response time and evaluated answer quality.

## Conclusion

Different LLMs have different response speeds and
output styles. LangChain makes it easier to switch
between different model providers.
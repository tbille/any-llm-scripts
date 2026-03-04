
from any_llm import AnyLLM

llm = AnyLLM.create("llamafile")

response = llm.completion(
    model="llava-v1.5-7b",
    messages=[{"role": "user", "content": "Hello!"}],
)

print(response.choices[0].message.content)

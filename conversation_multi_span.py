from any_llm import AnyLLM


def main() -> None:
    llm = AnyLLM.create(
        "llamafile",
        client_name="script-demo",
    )
    session_label = "demo-session-001"

    prompts = [
        "Give me a short greeting.",
        "Now give me one fun fact about llamas.",
        "Summarize both responses in one sentence.",
    ]

    for index, prompt in enumerate(prompts, start=1):
        response = llm.completion(
            model="llava-v1.5-7b",
            messages=[{"role": "user", "content": prompt}],
            session_label=session_label,
        )
        print(f"[{index}] {response.choices[0].message.content}")


if __name__ == "__main__":
    main()

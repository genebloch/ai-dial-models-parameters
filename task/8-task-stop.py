from task.app.main import run

# Try `stop`: stop generation when encountering specific strings.
# Prompt idea: "Explain the key components of a Large Language Model architecture"

AVAILABLE_MODELS = [
    "gpt-4o",
    "claude-3-7-sonnet@20250219",
    "gemini-2.5-pro",
]


def select_model() -> str:
    print("Select a model to use:")
    for idx, name in enumerate(AVAILABLE_MODELS, start=1):
        print(f"  [{idx}] {name}")
    choice = input("Enter number (default 1): ").strip()
    if not choice:
        return AVAILABLE_MODELS[0]
    try:
        idx = int(choice)
        if 1 <= idx <= len(AVAILABLE_MODELS):
            return AVAILABLE_MODELS[idx - 1]
    except ValueError:
        pass
    print("Invalid choice. Falling back to default model.")
    return AVAILABLE_MODELS[0]


def select_stop() -> str | list[str]:
    print("Enter stop sequence(s). Use '|' to separate multiple values.")
    print("Examples: \n  \\n\\n (double newline) \n  **Embedding Layer**|**Transformer Blocks**|**Training**")
    choice = input("Stop value(s) (default \\n\\n): ").strip()
    if not choice:
        return "\n\n"
    if "|" in choice:
        parts = [p.strip() for p in choice.split("|") if p.strip()]
        return parts if parts else "\n\n"
    return choice


if __name__ == "__main__":
    model = select_model()
    stop_val = select_stop()
    print(f"Using: {model} with stop={stop_val}")
    print("Tip: Set print_only_content=False to see finish_reason=stop.")
    run(
        deployment_name=model,
        stop=stop_val,
        print_request=True,
        print_only_content=False,
    )

# With `stop`, you can enforce guardrails or policy stops.
# The `finish_reason` becomes `stop`.
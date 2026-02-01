from task.app.main import run

# Try `max_tokens` to cap response length.
# Prompt idea: "What is token when we are working with LLM?"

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


def select_max_tokens() -> int:
    choice = input("Enter max_tokens (positive integer, default 10): ").strip()
    if not choice:
        return 10
    try:
        val = int(choice)
        if val > 0:
            return val
    except ValueError:
        pass
    print("Invalid max_tokens. Using 10.")
    return 10


if __name__ == "__main__":
    model = select_model()
    mt = select_max_tokens()
    print(f"Using: {model} with max_tokens={mt}")
    print("Tip: Observe finish_reason becomes 'length' when truncated.")
    run(
        deployment_name=model,
        max_tokens=mt,
        print_request=True,
        print_only_content=False,
    )

# With small `max_tokens`, finish_reason will be `length` and content will be clearly unfinished.
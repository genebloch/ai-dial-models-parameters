from task.app.main import run

# Try `presence_penalty` (-2.0..2.0). Higher encourages new topics.
# Prompt idea: "What is an entropy in LLM's responses?"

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


def select_presence_penalty() -> float:
    print("Choose presence_penalty (-2.0..2.0). Higher = more topic diversity.")
    choice = input("Enter value (default 0.0): ").strip()
    if not choice:
        return 0.0
    try:
        val = float(choice)
        # Clamp to allowed range
        return max(-2.0, min(2.0, val))
    except ValueError:
        print("Invalid number. Using 0.0.")
        return 0.0


if __name__ == "__main__":
    model = select_model()
    pp = select_presence_penalty()
    print(f"Using: {model} with presence_penalty={pp}")
    print("Tip: Higher presence_penalty should broaden topic coverage.")
    run(
        deployment_name=model,
        presence_penalty=pp,
        print_request=True,
        print_only_content=True,
    )

# For Anthropic and Gemini, `presence_penalty` may be ignored.
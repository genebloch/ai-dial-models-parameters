from task.app.main import run

# Try `frequency_penalty` (range: -2.0..2.0). Higher reduces repetition.
# Prompt idea: "Explain the water cycle in simple terms for children"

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


def select_frequency_penalty() -> float:
    print("Choose frequency_penalty (-2.0..2.0). Higher = less repetition.")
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
    fp = select_frequency_penalty()
    print(f"Using: {model} with frequency_penalty={fp}")
    print("Tip: Compare repetition at low vs high penalties.")
    run(
        deployment_name=model,
        frequency_penalty=fp,
        print_request=True,
        print_only_content=True,
    )

# Note: Extreme negative values may run longer or produce repetitive outputs.
# For Anthropic and Gemini, `frequency_penalty` may be ignored.
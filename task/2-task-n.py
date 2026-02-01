from task.app.main import run

# Try the `n` parameter with different models (`deployment_name`).
# `n` controls how many chat completion choices to generate.
# You'll be prompted; ask: "Why is the snow white?"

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


def select_n() -> int:
    print("How many choices to generate (n ∈ [1..5])?")
    choice = input("Enter n (default 1): ").strip()
    if not choice:
        return 1
    try:
        n_val = int(choice)
        if 1 <= n_val <= 5:
            return n_val
    except ValueError:
        pass
    print("Invalid n. Falling back to n=1.")
    return 1


if __name__ == "__main__":
    model = select_model()
    n_val = select_n()
    print(f"Using: {model} with n={n_val}")
    print("Tip: Ask 'Why is the snow white?' to compare choices.")
    # Set print_request=True to view the full response with multiple choices
    run(
        deployment_name=model,
        n=n_val,
        print_request=True,
        print_only_content=False,
    )

# Pay attention to the number of choices in the response!
# If you have worked with ChatGPT, you may have seen responses where ChatGPT offers multiple options.
# This is done with the `n` parameter.

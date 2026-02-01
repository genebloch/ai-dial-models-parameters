from task.app.main import run

# Try the `seed` parameter to reduce randomness. Any integer works.
# Prompt idea: "Name a random animal"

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


def select_seed() -> int:
    choice = input("Enter seed (integer, default 42): ").strip()
    if not choice:
        return 42
    try:
        return int(choice)
    except ValueError:
        print("Invalid integer. Using 42.")
        return 42


def select_n() -> int:
    choice = input("How many choices to generate (n ∈ [1..5], default 5): ").strip()
    if not choice:
        return 5
    try:
        n_val = int(choice)
        if 1 <= n_val <= 5:
            return n_val
    except ValueError:
        pass
    print("Invalid n. Using 5.")
    return 5


if __name__ == "__main__":
    model = select_model()
    seed_val = select_seed()
    n_val = select_n()
    print(f"Using: {model} with seed={seed_val}, n={n_val}")
    print("Tip: Ask 'Name a random animal' and compare choices.")
    run(
        deployment_name=model,
        seed=seed_val,
        n=n_val,
        print_request=True,
        print_only_content=False,
    )

# Check choices content: with a fixed seed, outputs should be mostly the same.
# For Anthropic and Gemini, `seed` may be ignored.
from task.app.main import run

# Try the `temperature` parameter that controls the randomness of the output
# (creativity vs determinism). Range: 0.0 to 2.0, Default: 1.0.
# Prompt suggestion: "Describe the sound that the color purple makes when it's angry"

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


def select_temperature() -> float:
    print("Choose temperature (0.0–2.0). Higher = more creative.")
    choice = input("Enter temperature (default 1.0): ").strip()
    if not choice:
        return 1.0
    try:
        t = float(choice)
        if 0.0 <= t <= 2.0:
            return t
        print("Out of range. Clamping to [0.0, 2.0].")
        return max(0.0, min(2.0, t))
    except ValueError:
        print("Invalid number. Falling back to 1.0.")
        return 1.0


if __name__ == "__main__":
    model = select_model()
    temperature = select_temperature()
    print(f"Using: {model} with temperature={temperature}")
    print("Tip: Try a whimsical prompt to see temperature effects.")
    run(
        deployment_name=model,
        temperature=temperature,
        print_request=True,
        print_only_content=False,
    )
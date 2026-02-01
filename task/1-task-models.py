from task.app.main import run

# HINT: All available models you can find here: https://ai-proxy.lab.epam.com/openai/models

# Try different models (`deployment_name`) with the user request:
# "What LLMs can do?" (you'll type it when prompted)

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


if __name__ == "__main__":
    model = select_model()
    print(f"Using: {model}")
    print("Tip: Ask 'What LLMs can do?' to compare outputs.")
    run(
        deployment_name=model,
        print_request=True,  # Set to False if you don't want to see request details
        print_only_content=False,  # Set to True to print only the content of the response
    )

# The main goal of this task is to explore the functional capabilities of DIAL to be able to work with different
# LLMs through unified API
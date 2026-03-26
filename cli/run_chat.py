import requests

DEFAULT_API_URL = "http://localhost:8000/v1/chat/completions"


def get_config():
    print("=== Chat Configuration ===")

    api_url = input(f"API URL [{DEFAULT_API_URL}]: ").strip()
    if not api_url:
        api_url = DEFAULT_API_URL

    token = input("Auth Token (press Enter if none): ").strip()

    print("\nStarting chat...\n")
    return api_url, token


def chat_loop(api_url, token):
    messages = []

    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Exiting chat.")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = requests.post(
                api_url,
                headers=headers,
                json={
                    "model": "adapter",
                    "messages": messages
                },
                timeout=60
            )

            if response.status_code != 200:
                print(f"Error: {response.text}\n")
                continue

            data = response.json()
            reply = data["choices"][0]["message"]["content"]

            messages.append({"role": "assistant", "content": reply})

            print(f"Assistant: {reply}\n")

        except Exception as e:
            print(f"Request failed: {e}\n")


if __name__ == "__main__":
    api_url, token = get_config()
    chat_loop(api_url, token)
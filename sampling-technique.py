from openai import OpenAI
client = OpenAI()

def chat_with_model(prompt, temperature, top_p):
    with client.responses.stream(
        model="gpt-4.1-mini",
        input=prompt,
        temperature=temperature,
        top_p=top_p
    ) as stream:

        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)

    print("\n--- Stream complete ---")

if __name__ == "__main__":
    while True:
        prompt = input("Enter your prompt: ")
        temperature = float(input("Set temperature (0.0 to 1.0): "))
        top_p = float(input("Set top-p (0.0 to 1.0): "))
        chat_with_model(prompt, temperature, top_p)

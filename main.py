import os
from dotenv import load_dotenv
from google.genai import Client, types
import sys



def main():
    # Load environment variables
    load_dotenv()

    # Collect input
    args = sys.argv[1:]
    verbose = args.pop() == "--verbose"

    # Validate input
    if not args:
        print("Please provide a prompt.")
        sys.exit(1)

    # Setup api client
    api_key = os.environ.get("GEMINI_API_KEY")
    client = Client(api_key=api_key)

    # Create prompt
    prompt = " ".join(args)

    generate_content(client, prompt, verbose)


def generate_content(client, prompt, verbose):
    if verbose:
        print(f'User prompt: {prompt}')

    # Create a list of messages
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    
    # Send request
    for message in messages:
        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=message,
        )

        # Process response and generate output
        if verbose:
            print(response.text)
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()

import os
from dotenv import load_dotenv
from google import genai
import sys

load_dotenv()
API_KEY = os.environ.get("GEMINI_API_KEY")
PROJECT_ID = os.environ.get("PROJECT_ID")
client = genai.Client(
    api_key=API_KEY
)


def main():
    prompt = sys.argv[1:] 

    if len(prompt) < 1:
        print("Please provide a prompt.")
        sys.exit(1)

    response = client.models.generate_content(
        model='gemini-2.0-flash-001', 
        contents=prompt,
    )
    print(response.text)
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")



if __name__ == "__main__":
    main()

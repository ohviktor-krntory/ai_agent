import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("API key is None!")

else:

    client = genai.Client(api_key=api_key)

    # setup user prompt
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=args.user_prompt
    )

    if response.usage_metadata is not None:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print(f"Response:")
        print(response.text)
    else:
        raise RuntimeError("Failed API request")

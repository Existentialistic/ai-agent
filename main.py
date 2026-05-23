import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from google.genai import types
from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def main():
    if api_key is None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    model = "gemini-2.5-flash"

    function_responses = []
    for _ in range(20):
        response = client.models.generate_content(
            model=model,
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

        if response.usage_metadata is None:
            raise RuntimeError("client response usage metadata is none")

        for candidate in response.candidates:
            messages.append(candidate.content)

        if args.verbose:
            print(f"User prompt: {messages}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if not response.function_calls:
            print(response.text)
            break
        for function_call in response.function_calls:
            function_call_result = call_function(function_call)
            if not function_call_result.parts:
                raise Exception(f".parts list is empty for function call {function_call.name} with args {args}")
            if function_call_result.parts[0].function_response is None:
                raise Exception(f"Function response is None and not a FunctionResponse object for {function_call.name} with args {args}")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f"Result of function call is none for {function_call.name} with args {args}")
            function_responses.append(function_call_result.parts[0])
            messages.append(types.Content(role="user", parts=function_responses))
            if args.verbose:
                print(f"-> {function_responses}")
    else:
        print("Reached max iterations")
        sys.exit(1)


if __name__ == "__main__":
    main()

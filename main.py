import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from argparse import ArgumentParser
from prompts import system_prompt
from call_function import available_functions, call_function

def get_prompt():
  parser = ArgumentParser(description="Chatbot")
  parser.add_argument("user_prompt", type=str, help="User prompt")
  parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
  args = parser.parse_args()
  return args

def main():
  api_key = os.environ.get("GEMINI_API_KEY")
  if api_key is None: raise RuntimeError("api_key is not found")
  client = genai.Client(api_key=api_key)
  args = get_prompt()
  if args.verbose: print(f"User prompt: {args.user_prompt}")
  messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
  response = client.models.generate_content(
      model="gemini-2.5-flash",
      contents=messages,
      config=types.GenerateContentConfig(
        system_instruction=system_prompt, 
        temperature=0,
        tools=[available_functions]
      )
  )
  if response.usage_metadata is None: raise RuntimeError("response.usage_metadata is None")
  
  if args.verbose:
    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)
  for function_call in response.function_calls:
    function_call_result = call_function(function_call, args.verbose)
    if function_call_result.parts is None or len(function_call_result.parts) == 0:
      raise Exception('Error: variable function_call_result.parts is empty')
    if args.verbose:
      print(f"-> {function_call_result.parts[0].function_response.response}")

if __name__ == "__main__":
  load_dotenv()
  main()
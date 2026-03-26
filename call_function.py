from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_files_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_files_content, schema_write_file, schema_run_python_file],
)

function_map = {
  'get_files_info': get_files_info,
  'get_file_content': get_file_content,
  'run_python_file': run_python_file,
  'write_file': write_file,
}

def print_function_call(function_name: str, args:dict[str]|None, verbose=False):
  if verbose: 
    return print(f"Calling function: {function_name}({args})")
  print(f" - Calling function: {function_name}")

def call_function(function_call: types.FunctionCall, verbose=False):
  function_name = function_call.name or ""
  if function_name is None:
      return types.Content(
          role="tool",
          parts=[
              types.Part.from_function_response(
                  name=function_name,
                  response={"error": f"Unknown function: {function_name}"},
              )
          ],
      )
  args = dict(function_call.args) if function_call.args else {}
  print_function_call(function_name, args, verbose=False)
  args['working_directory'] = "./calculator"
  function_result = function_map[function_name](**args)
  return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_name,
            response={"result": function_result},
        )
    ],
  )
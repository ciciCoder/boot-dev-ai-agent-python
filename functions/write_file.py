import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within a specified working directory, ensuring the path is valid and secure, creating any missing directories, and preventing writes outside the allowed location.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the relative path to the target file (from the working directory) that specifies which file should be read.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="the string data that will be written into the target file, replacing any existing contents.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
  try:
    work_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(work_dir_abs, file_path))
    if os.path.commonpath([work_dir_abs, target_path]) != work_dir_abs: return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_path): return f'Error: Cannot write to "{file_path}" as it is a directory'
    parent_dir = os.path.normpath(os.path.join(target_path, '../'))
    os.makedirs(parent_dir, exist_ok=True)
    with open(target_path, "w") as file:
      file.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
  except Exception as e:
    return f"Error: unexpected error - {e}"

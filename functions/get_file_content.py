import os
from config import MAX_CHARS
from google.genai import types

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="A secure utility that reads a file’s contents from within a specified directory, preventing unauthorized access and limiting output size.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the relative path to the target file (from the working directory) that specifies which file should be read.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
  try:
    work_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(work_dir_abs, file_path))
    is_outside_work_dir = os.path.commonpath([work_dir_abs, file_path_abs]) != work_dir_abs
    if is_outside_work_dir: return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path_abs): return f'Error: File not found or is not a regular file: "{file_path}"'
    content = None
    with open(file_path_abs) as file:
      content = file.read(MAX_CHARS)
      if file.read(1): content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    return content
  except Exception as e:
    return f"Error: unexpected error - {e}"
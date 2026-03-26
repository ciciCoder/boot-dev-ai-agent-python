import subprocess
import os
from subprocess import CompletedProcess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within a restricted working directory, ensuring it exists and is valid, optionally passing arguments, and returning its stdout/stderr output or any execution errors.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the relative path to the target Python file (from the working directory) to be executed.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="an optional list of command-line arguments passed to the Python script during execution. (default is None)",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)


def completed_process_output_string(completed_process: CompletedProcess[str]):
  output_string = []
  if completed_process.returncode != 0: output_string.appned("Process exited with code X")
  if completed_process.stderr is None and completed_process.stdout is None: 
    output_string.append("No output produced")
    return "\n".join(output_string)
  if completed_process.stdout is not None and completed_process.stdout != '': output_string.append(f'STDOUT: {completed_process.stdout}')
  if completed_process.stderr is not None and completed_process.stderr != '': output_string.append(f'STDERR: {completed_process.stderr}')
  return "\n".join(output_string)

def run_python_file(working_directory, file_path, args=None):
  try:
    abs_work_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))
    if os.path.commonpath([abs_work_dir, abs_file_path]) != abs_work_dir: 
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
      return f'Error: "{file_path}" does not exist or is not a regular file'
    if abs_file_path[-3:] != '.py':
      return f'Error: "{file_path}" is not a Python file'
    command = ["python", abs_file_path]
    if args is not None: command.extend(args)
    print(*command)
    completed_process = subprocess.run(
      args=command, 
      text=True, 
      timeout=30, 
      capture_output=True
    )
    return completed_process_output_string(completed_process)
  except Exception as e:
    return f"Error: executing Python file: {e}"

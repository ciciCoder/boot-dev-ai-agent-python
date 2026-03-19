import os
def get_files_info(working_directory, directory="."):
  try:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    if not os.path.isdir(target_dir): return f'Error: "{directory}" is not a directory'
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir: return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    def print_dir_contents(target_dir):
      results = []
      for item in os.listdir(target_dir):
        path = os.path.join(target_dir, item)
        is_dir = os.path.isdir(path)
        file_size = os.path.getsize(path)
        results.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
      return "\n".join(results)

    return print_dir_contents(target_dir)
  except Exception as e:
    return f"Error: unexpected error - {e}"
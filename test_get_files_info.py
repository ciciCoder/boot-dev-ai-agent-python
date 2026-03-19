from functions.get_files_info import get_files_info
import textwrap
test_cases = [
  (
   ("calculator", "."),
  """
  - main.py: file_size=719 bytes, is_dir=False
  - tests.py: file_size=1331 bytes, is_dir=False
  - pkg: file_size=44 bytes, is_dir=True
  """
  ),
  (
   ("calculator", "pkg"),
  """
  - main.py: file_size=719 bytes, is_dir=False
  - tests.py: file_size=1331 bytes, is_dir=False
  - pkg: file_size=44 bytes, is_dir=True
  """
  ),
  (
   ("calculator", "/bin"),
  """
  - main.py: file_size=719 bytes, is_dir=False
  - tests.py: file_size=1331 bytes, is_dir=False
  - pkg: file_size=44 bytes, is_dir=True
  """
  ),
  (
   ("calculator", "../"),
  """
  - main.py: file_size=719 bytes, is_dir=False
  - tests.py: file_size=1331 bytes, is_dir=False
  - pkg: file_size=44 bytes, is_dir=True
  """
  ),
]

def main ():
  for test in test_cases:
    work_dir, directory = test[0]
    result = get_files_info(work_dir, directory)
    print(f"Result for '{directory}' directory:")
    print(result)

if __name__ == '__main__':
  main()
from functions.get_file_content import get_file_content
import unittest

TEST_CASES = [
  ("calculator", "main.py"),
  ("calculator", "pkg/calculator.py"),
  ("calculator", "/bin/cat"),
  ("calculator", "pkg/does_not_exist.py"),
]

def main():
  for test in TEST_CASES:
    work_dir, file_path = test
    result = get_file_content(work_dir, file_path)
    print(result)
  
if __name__ == "__main__":
  main()
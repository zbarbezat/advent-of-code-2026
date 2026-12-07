
from pathlib import Path

def read_input(n, test_n = None):
    '''
    n is the id of the problem
    '''
    repo_root = Path(__file__).parent.parent
    if test_n:
        file_path = repo_root / str(n) / ("test_" + str(test_n) + ".txt")
    else:
        file_path = repo_root / str(n) / "input.txt"

    with open(file_path, 'r') as file:
        content = file.read()

    return content.strip('\n')
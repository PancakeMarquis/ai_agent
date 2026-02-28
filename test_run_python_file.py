from functions.run_python_file import run_python_file

def test():
    result = run_python_file("calculator", "main.py")
    print("Result for current file:")
    print(result)
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result for running calculation:")
    print(result)

    result = run_python_file("calculator", "tests.py")
    print("Result for running tests:")
    print(result)

    result = run_python_file("calculator", "../main.py")
    print("Result for running false directory:")
    print(result)

    result = run_python_file("calculator", "nonexistent.py")
    print("Result for running fake file:")
    print(result)

    result = run_python_file("calculator", "lorem.txt")
    print("Result for running text file:")
    print(result)


if __name__ == "__main__":
    test()
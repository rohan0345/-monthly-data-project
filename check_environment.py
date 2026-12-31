import sys

def check_environment():
    print("Python version:", sys.version)

    if sys.version_info >= (3, 11):
        print("Environment check: PASSED")
        return True

    print("Environment check: FAILED")
    return False


if __name__ == "__main__":
    if not check_environment():
        sys.exit(1)
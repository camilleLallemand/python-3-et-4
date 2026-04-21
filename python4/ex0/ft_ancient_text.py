import sys


def ancien_text():
    if len(sys.argv) != 2:
        print("Usage: python3 ft_ancient_text.py <text>")
        return
    file = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file}'")
    try:
        with open(file, 'r') as f:
            text = f.read()
            print(text)
        print(f"File {file} closed.")
    except FileNotFoundError:
        print(f"Error: File '{file}' not found.")
    except PermissionError:
        print(f"Error: Permission denied for file '{file}'.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    ancien_text()

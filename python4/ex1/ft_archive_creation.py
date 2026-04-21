import sys


def ancien_text():
    if len(sys.argv) != 2:
        print("Usage: python3 ft_ancient_text.py <text>")
        return
    file = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file}'")
    print("---\n")
    try:
        with open(file, 'r') as f:
            text = f.read()
            print(text)
        print(f"File {file} closed.")
    except FileNotFoundError:
        print(f"Error: File '{file}' not found.")
        return
    except PermissionError:
        print(f"Error: Permission denied for file '{file}'.")
        return
    except Exception as e:
        print(f"An error occurred: {e}")
        return

    print("\nTransform data:")
    print("---\n")
    transformed = [line.rstrip() + "#" for line in text.splitlines()]
    for line in transformed:
        print(line)
    print("\n---")

    save = input("Entre new file name (or empty): ")
    if not save:
        print("Not saving data.")
        return
    try:
        print(f"Saving data to '{save}'")
        with open(save, 'w') as f:
            f.write("\n".join(transformed))
        print(f"Data saved in file '{save}'")
    except Exception as e:
        print(f"An error occurred while saving: {e}")


if __name__ == "__main__":
    ancien_text()

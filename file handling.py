def read_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.readlines()
        return content
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied when trying to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred while reading the file: {e}")
    return None

def write_modified_file(content, new_filename):
    try:
        # Example modification: convert all text to uppercase
        modified_content = [line.upper() for line in content]
        with open(new_filename, 'w') as file:
            file.writelines(modified_content)
        print(f"Modified file written to '{new_filename}'.")
    except Exception as e:
        print(f"An error occurred while writing the file: {e}")

def main():
    filename = input("Enter the name of the file to read: ")
    content = read_file(filename)
    
    if content is not None:
        new_filename = input("Enter the name for the new (modified) file: ")
        write_modified_file(content, new_filename)

if __name__ == "__main__":
    main()
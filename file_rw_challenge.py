import os

def process_file():
    """
    Reads content from a user-specified file, modifies it, and writes the
    modified content to a new user-specified file.
    Includes error handling for file operations.
    """
    input_filename = input("Please enter the name of the input file: ")
    output_filename = input("Please enter the name of the output file for modified content: ")

    original_content = ""
    modified_content = ""

    # --- Error Handling Lab: Read File ---
    try:
        with open(input_filename, 'r', encoding='utf-8') as file:
            original_content = file.read()
        print(f"\nSuccessfully read content from '{input_filename}'.")
        print("--- Original Content ---")
        print(original_content)
        print("------------------------")

        # --- File Read & Write Challenge: Modify Content ---
        # For this example, we'll convert the text to uppercase and add a header.
        modified_content = f"--- MODIFIED CONTENT FROM {input_filename.upper()} ---\n\n"
        modified_content += original_content.upper()
        modified_content += "\n\n--- END OF MODIFIED CONTENT ---"

    except FileNotFoundError:
        print(f"\nError 🚨: The file '{input_filename}' was not found.")
        print("Please ensure the file exists in the correct directory and try again.")
        return # Exit the function if the input file isn't found
    except IOError as e:
        print(f"\nError 🚨: Could not read from '{input_filename}'. Details: {e}")
        print("Please check file permissions or if it's currently in use.")
        return # Exit the function if there's an I/O error

    # --- File Read & Write Challenge: Write Modified Version to New File ---
    try:
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        print(f"\nSuccessfully wrote modified content to '{output_filename}'.")
        print("You can now check the new file to see the changes.")
        print("\n--- Modified Content Written ---")
        print(modified_content)
        print("------------------------------")
    except IOError as e:
        print(f"\nError 🚨: Could not write to '{output_filename}'. Details: {e}")
        print("Please check write permissions or if the file path is valid.")

# Ensure the function runs when the script is executed
if __name__ == "__main__":
    # Create a dummy input file for demonstration purposes if it doesn't exist
    if not os.path.exists("input.txt"):
        with open("input.txt", "w", encoding="utf-8") as f:
            f.write("Hello, this is a sample line.\n")
            f.write("This is the second line of the file.\n")
            f.write("Python file handling is fun!")
        print("Created 'input.txt' for demonstration.")

    process_file()

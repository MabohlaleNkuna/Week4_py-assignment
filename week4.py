def file_read_write(input_file, output_file):
    try:
        # Open and read content from the input file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Write modified content to a new output file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File has been read from '{input_file}' and written to '{output_file}' successfully!")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{input_file}'.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


# Main program
if __name__ == "__main__":
    input_file = input("Enter the filename to read: ")
    output_file = "modified_output.txt"

    file_read_write(input_file, output_file)

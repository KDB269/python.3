def read_and_write_file():
    # Ask user for the filename
    input_file = input("Enter the filename to read: ")
    output_file = "modified_" + input_file

    try:
        # Try opening the file for reading
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ Successfully created '{output_file}' with modified content.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: Permission denied while accessing '{input_file}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the program
read_and_write_file()

def modify_content(content):
    # Example modification: convert to uppercase
    return content.upper()

def read_and_write_file(input_path, output_path):
    try:
        with open(input_path, 'r') as infile:
            original = infile.read()
        modified = modify_content(original)
        with open(output_path, 'w') as outfile:
            outfile.write(modified)
        print(f"Modified content written to '{output_path}'")
    except FileNotFoundError:
        print(f"File '{input_path}' not found.")
    except IOError as e:
        print(f"I/O error occurred: {e}")




def get_filename_and_process():
    filename = input("Enter the filename to read: ")
    output_filename = "modified_" + filename
    read_and_write_file(filename, output_filename)
get_filename_and_process()# file_handling.py
def process_text(text):
    return text.upper()
    

def read_file(input_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        return file.read()
    

def write_file(output_file, content):
    with open(output_file, 'w', encoding='utf_8') as file:
        file.write(content)


def main():
    input_filename= 'input.text'
    output_filename= 'output.text'

    try:
        raw_text= read_file(input_filename)

        processed_text= process_text(raw_text)

        write_file(output_filename, processed_text)

        print(f"Processing completete.Output written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
    if __name__ == "__main__":
        main()
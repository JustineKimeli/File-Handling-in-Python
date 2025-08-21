#define a simple file handling script
def process_text(text):
    #convert to upp ercase as an example of processing
    return text.upper()
    
#define functions for reading and writing files
def read_file(input_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        return file.read()
    
#define function to write processed content to a file
def write_file(output_file, content):
    with open(output_file, 'w', encoding='utf_8') as file:
        file.write(content)

#define function that cordianates the file handling process
def main():
    input_filename= 'input.text'
    output_filename= 'output.text'

    try:
        raw_text= read_file(input_filename)
        # Process the raw text
        processed_text= process_text(raw_text)
        # Write the processed text to the output file
        write_file(output_filename, processed_text)

        #prints a confirmation message
        print(f"Processing completete.Output written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")
    if __name__ == "__main__":
        main()
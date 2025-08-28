import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):

    try:
        abs_path = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        if not full_path.startswith(abs_path):
            raise ValueError(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(full_path):
            raise ValueError(f'Error: File not found or is not a regular file: "{file_path}"')
        

        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if len(file_content_string) == MAX_CHARS:
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    
    except Exception as e:
        return str(f'Error: {e}')
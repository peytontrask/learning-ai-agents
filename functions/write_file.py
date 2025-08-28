

import os


def write_file(working_directory, file_path, content):

    try:
        abs_path = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        if not full_path.startswith(abs_path):
            raise ValueError(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')


        with open(full_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return str(f'Error: {e}')
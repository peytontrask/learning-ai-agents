import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):

    try:
        abs_path = os.path.abspath(working_directory)
        directory_path = os.path.abspath(os.path.join(working_directory, directory))

        if not directory_path.startswith(abs_path):
            raise ValueError(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

        if not os.path.isdir(directory_path):
            raise ValueError(f'Error: "{directory}" is not a directory')
        
        files = []
        for item in os.listdir(directory_path):
            file_name = item
            file_size = os.path.getsize(os.path.join(directory_path, item))
            is_directory = os.path.isdir(os.path.join(directory_path, item))
            files.append(f"- {file_name}: file_size={file_size} bytes, is_dir={is_directory}")

        return "\n".join(files)

    except Exception as e:
        return str(f'Error: {e}')

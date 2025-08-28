

import os
import subprocess
from sys import stderr
from config import PROCESS_TIMEOUT


def run_python_file(working_directory, file_path, args=[]):

    try:
        abs_path = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(working_directory, file_path))

        if not full_path.startswith(abs_path):
            raise ValueError(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

        if not os.path.exists(full_path):
            raise ValueError(f'Error: File "{file_path}" not found.')
        
        if not full_path.endswith('.py'):
            raise ValueError(f'Error: "{file_path}" is not a Python file.')

        # capture stdout and stderr
        result = subprocess.run(
            ['python', full_path] + args,
            cwd=working_directory,  # Set the working directory
            timeout=PROCESS_TIMEOUT,  # Set the process timeout
            stdout=subprocess.PIPE,  # Capture standard output
            stderr=subprocess.PIPE,  # Capture standard error
        )

        # if not output produced return  "No output produced."
        stdout = result.stdout.decode().strip()
        stderr = result.stderr.decode().strip()
        if not stdout and not stderr:
            return "No output produced."

        if result.returncode != 0:
            process_exit = f'Process exited with code {result.returncode}'
            return f'STDOUT: {stdout}\nSTDERR: {stderr}\n{process_exit}'

        return f'STDOUT: {stdout}\nSTDERR: {stderr}'

    except Exception as e:
        return str(f'Error: {e}')
    

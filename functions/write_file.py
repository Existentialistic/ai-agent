import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        if not os.path.commonpath([abs_path, target_file]) == abs_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory\n'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory\n'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{target_file}" ({len(content)} characters written)\n'

    except Exception as e:
        return f'Error: Failed to write to {file_path} in {working_directory}. Exception: {str(e)}\n'


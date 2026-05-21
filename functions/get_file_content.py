import os

MAX_CHARS = 10_000


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_path, file_path))
        if not os.path.commonpath([abs_path, target_path]) == abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory\n'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"\n'

        with open(target_path, "r") as f:
            content = ""
            content += f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content + "\n"
    except Exception as e:
        return f"Error: Failed to open {file_path} in {working_directory}. Exception: {str(e)}\n"

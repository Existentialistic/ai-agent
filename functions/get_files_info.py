import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        if not os.path.commonpath([abs_path, target_dir]) == abs_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory\n'


        info = ""
        for file_name in os.listdir(target_dir):

            file_size = os.path.getsize(target_dir + "/" + file_name)
            is_dir = os.path.isdir(target_dir + "/" + file_name)

            info += f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}\n"

        return info
    except Exception as e:
        return (f"Error: Failed to get files info from directory {directory} "
                f"in {working_directory}. Exception: {str(e)}\n")




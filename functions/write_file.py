import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to a specified file relative to the working directory, overwriting its current contents",
    parameters=types.Schema(

        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file",
            )
        },
        required=["file_path", "content"]
    ),
)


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


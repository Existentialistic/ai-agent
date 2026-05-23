from __future__ import annotations
from google.genai import types
import os
import subprocess

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes specified file with the provided arguments",
    parameters=types.Schema(

        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="optional command-line arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            )
        },
        required=["file_path"]
    ),
)



def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        if not os.path.commonpath([abs_path, target_file]) == abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory\n'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file\n'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file\n'

        command = ["python3", target_file]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = ""
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}\n"
        if completed_process.stderr is None and completed_process.stdout is None:
            output += "No output produced\n"
        else:
            output += f"STDOUT: {completed_process.stdout}\n"
            output += f"STDERR: {completed_process.stderr}\n"
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}\n"

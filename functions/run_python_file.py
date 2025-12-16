import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File "{file_path}" not found.'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        completed_process = subprocess.run(
            ["python", target_file, *args],
            timeout=30,
            capture_output=True,
            cwd=working_dir_abs
        )

        result = ""

        if completed_process.stdout:
            result += f"STDOUT: {completed_process.stdout.decode('utf-8')}\n"

        if completed_process.stderr:
            result += f"STDERR: {completed_process.stderr.decode('utf-8')}\n"

        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}\n"

        if not completed_process.stdout and not completed_process.stderr:
            result += f"No output produced\n"

        return result.strip()

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file and returns the output, constrained to the working directory. If there is an error, it will return the error message.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments to pass to the Python file. If no arguments are provided, the file will be executed without any arguments. Arguments should be provided as a list of strings.",
                items=types.Schema(
                    type=types.Type.STRING
                ),
            ),
        },
    ),
)

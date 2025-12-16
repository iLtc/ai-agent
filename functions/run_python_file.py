import os
import subprocess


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
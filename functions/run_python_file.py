import os 
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return  f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        run_python_process = subprocess.run(command, cwd=working_dir_abs, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,timeout=30)
        parts = []
        if run_python_process.returncode != 0:
            parts.append(f"Process exited with code {run_python_process.returncode}")
        std_process = run_python_process.stdout
        stderr_process =  run_python_process.stderr
        if not std_process.strip() and not stderr_process.strip():
            parts.append("No output produced")
        if std_process.strip():
            parts.append(f"STDOUT: {std_process}")
        if stderr_process.strip():
            parts.append(f"STDERR: {stderr_process}")
        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in a specified directory relative to the working directory, providing a standard output and error output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of python file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Arguments for the python file that is being excuted. Defaults to None",
                
            )
        },
    ),
)
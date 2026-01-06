import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    try:
        # Input validation
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_dir.endswith(".py"):
           return  f'Error: "{file_path}" is not a Python file'
        
        # actual operation 

        command = ["python", target_dir]
        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command, 
            cwd=working_dir_abs,
            capture_output=True,
            timeout=30, 
            text=True
        )
        
        result = []
        if completed_process.returncode != 0:
            result.append(f"Process exited with code {completed_process.returncode}")

        if not completed_process.stdout.strip and not completed_process.stderr:
            result.append("No output produced")
        else:
            # If stdout has content, add it with prefix
            if completed_process.stdout:
                result.append(f"STDOUT:\n{completed_process.stdout}")
            
            # If stderr has content, add it with prefix
            if completed_process.stderr:
                result.append(f"STDERR:\n{completed_process.stderr}")


        return "\n".join(result)
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run Python file specified directory relative to the working directory, providing STDOUT and STDERR content if available",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the .py file to execute, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
            type=types.Type.ARRAY,
            items=types.Schema(type=types.Type.STRING),
            description="Optional list of command-line arguments to pass to the script.",
            ),
        },
    ),
)
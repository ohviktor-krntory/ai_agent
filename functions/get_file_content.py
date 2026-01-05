import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):

    try:
        # Input validation
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{target_dir}"'
        
        # actual operation 

        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            # 2. Try to read exactly one more character
            if f.read(1):
                # 3. If that character exists, append the truncation message
                file_content_string += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
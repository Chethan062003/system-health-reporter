import subprocess
from typing import List


def run_command(command: List[str]) -> str:
    """
    Safely execute system commands.
    """

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )

        return result.stdout.strip()

    except FileNotFoundError:
        return f"Command not found: {' '.join(command)}"

    except subprocess.CalledProcessError as error:
        return f"Command failed: {error}"

    except Exception as error:
        return f"Unexpected error: {error}"
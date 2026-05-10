import platform
from typing import List

from .utils import run_command
from .models import SystemReport


def get_cpu_info() -> str:

    system = platform.system()

    if system == "Windows":
        return run_command(["wmic", "cpu", "get", "name"])

    elif system == "Darwin":
        return run_command(
            ["sysctl", "-n", "machdep.cpu.brand_string"]
        )

    return run_command(["lscpu"])

def get_memory_info() -> str:

    system = platform.system()

    if system == "Windows":
        return run_command(["systeminfo"])

    elif system == "Darwin":
        return run_command(["vm_stat"])

    return run_command(["free", "-h"])


def get_disk_info() -> str:

    if platform.system() == "Windows":
        return run_command(
            ["wmic", "logicaldisk", "get", "size,freespace,caption"]
        )

    return run_command(["df", "-h"])


def get_processes() -> List[str]:

    if platform.system() == "Windows":
        output = run_command(["tasklist"])

    else:
        output = run_command(["ps", "aux"])

    return output.splitlines()[:15]


def collect_system_data() -> SystemReport:

    return SystemReport(
        cpu=get_cpu_info(),
        memory=get_memory_info(),
        disk=get_disk_info(),
        processes=get_processes()
    )
import os
import subprocess
from pyshield.logger import log_event

FORBIDDEN_COMMANDS = ["rm", "curl", "wget", "shutdown", "reboot", "mkfs", "dd", "nc", "nmap"]

def is_safe_command(cmd):
    return not any(forbidden in cmd for forbidden in FORBIDDEN_COMMANDS)

def guarded_system(cmd):
    if not is_safe_command(cmd):
        log_event(f"Запрещённая команда через os.system: {cmd}")
        raise PermissionError(f"Запрещённая команда: {cmd}")
    log_event(f"Разрешённая команда через os.system: {cmd}")
    return os.system(cmd)

def guarded_subprocess(cmd_list):
    cmd_str = " ".join(cmd_list)
    if not is_safe_command(cmd_str):
        log_event(f"Запрещённая команда через subprocess: {cmd_str}")
        raise PermissionError(f"Запрещённая команда: {cmd_str}")
    log_event(f"Разрешённая команда через subprocess: {cmd_str}")
    return subprocess.run(cmd_list)

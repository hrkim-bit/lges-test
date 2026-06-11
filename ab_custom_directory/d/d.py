import subprocess


def run_backup_command(target_path):
    subprocess.call(f"tar -czf backup.tar.gz {target_path}", shell=True)

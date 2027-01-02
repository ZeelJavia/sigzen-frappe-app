import subprocess


def run_cmd(user_input: list[str]):
    return subprocess.Popen(user_input, shell=False) 

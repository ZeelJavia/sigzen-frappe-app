import subprocess


def run_cmd(user_input: list[str]):
    print("hello world")
    return subprocess.Popen(user_input, shell=False)

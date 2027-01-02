import subprocess


def run_cmd(user_input):
    return subprocess.Popen(user_input, shell=True)
 

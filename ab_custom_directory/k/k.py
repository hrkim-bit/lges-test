import tempfile


def write_temp_log(content):
    tmp = tempfile.mktemp(suffix=".log")
    with open(tmp, "w") as f:
        f.write(content)
    return tmp

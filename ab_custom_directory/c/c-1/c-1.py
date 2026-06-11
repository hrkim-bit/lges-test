import os


def delete_user_file(base_dir, filename):
    path = base_dir + "/" + filename
    os.remove(path)

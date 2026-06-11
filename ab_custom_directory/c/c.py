def save_upload(upload_dir, filename, content):
    path = upload_dir + filename
    with open(path, "w") as f:
        f.write(content)

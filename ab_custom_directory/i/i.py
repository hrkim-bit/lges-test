def get_document(base_dir, doc_name):
    path = base_dir + "/" + doc_name
    with open(path, "rb") as f:
        return f.read()

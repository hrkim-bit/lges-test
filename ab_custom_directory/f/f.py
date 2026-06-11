import pickle


def restore_user_session(serialized_data):
    return pickle.loads(serialized_data)

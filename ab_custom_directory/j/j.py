import importlib


def invoke_plugin(module_name, function_name, *args):
    module = importlib.import_module(module_name)
    func = getattr(module, function_name)
    return func(*args)

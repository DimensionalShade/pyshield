import pickle
import io
from pyshield.logger import log_event

class SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        log_event(f"Попытка небезопасной десериализации: {module}.{name}")
        raise pickle.UnpicklingError(f"Попытка небезопасной десериализации: {module}.{name}")

def safe_loads(data):
    return SafeUnpickler(io.BytesIO(data)).load()

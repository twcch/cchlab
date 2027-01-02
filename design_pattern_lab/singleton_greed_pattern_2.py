import threading


class SingletonGreed:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance == None:
            with cls._lock:
                if cls._instance == None:
                    cls._instance = super().__new__(cls)
        
        return cls._instance

s1 = SingletonGreed()
s2 = SingletonGreed()

print(s1 == s2)
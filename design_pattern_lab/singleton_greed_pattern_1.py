class SingletonGreed:
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        
        return cls._instance
    
s1 = SingletonGreed()
s2 = SingletonGreed()

print(s1 == s2)
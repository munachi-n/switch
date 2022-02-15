class Switch:
    def __init__(self, value):
        self.value = value
        self.matched = False
    
    def case(self, case_value, func, *args, **kwargs):
        if self.value == case_value:
            self.matched = True
            return func(*args, **kwargs)
        return self
    
    def default(self, func, *args, **kwargs):
        if not self.matched:
            return func(*args, **kwargs)

def switch(value):
    return Switch(value)

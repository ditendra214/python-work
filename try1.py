class Condition :
    def __init__(self, name, age):
        self.name = name
        self.age = age
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,word):
        if len(word) < 5:
            raise ValueError("this is invalid name enter correct name.")
        self._name = word
c = Condition("kingson",20)
print(c.name)
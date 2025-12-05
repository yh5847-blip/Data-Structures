class Outer:
    def __init__(self,data1,data2):
        self.Inner=self.Inner(data1)
        self.outdata=data2

    def get_data(self):
        return self.outdata

    class Inner:
        def __init__(self,data):
            self.innerdata=data

        def get_data(self):
            return self.innerdata

o=Outer(1,2)
print(o.get_data())
print(o.Inner.get_data())
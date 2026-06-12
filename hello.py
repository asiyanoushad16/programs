class student:
    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age
        
    def view(self):
            print("Name:",self.Name,"Age:",self.Age)
            
s=student("Asiya",23)
s.view()
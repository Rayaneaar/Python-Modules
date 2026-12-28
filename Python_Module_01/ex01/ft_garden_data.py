class Plant :
    def __init__(self , name : str , age : int , height : float):
        self.name = name
        self.ageInDays = age
        self.height = height
    def show(self):
        print(f"{self.name}: {self.height}cm, {self.ageInDays} days old")

def main():
    p1 = Plant("Rose" , 30 , 25)
    p1.show()

if __name__ == "__main__":
    main()

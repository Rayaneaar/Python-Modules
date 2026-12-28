class Plant :
    def __init__(self , name : str , age : int , height : float):
        self.name = name
        self.ageInDays = age
        self.height = height
    def show(self):
        print(f"{self.name}: {round(self.height , 2)}cm, {self.ageInDays} days old")
    def grow(self):
        self.height += 0.8
    def age(self):
        self.ageInDays += 1
   

def main():
    p1 = Plant("Rose" , 30 , 25)
    p1.show()
    for i in range(1 , 8):
        print(f"=== Day {i} ===")
        p1.grow()
        p1.age()
        p1.show()
        print(f"Growth this week: {round(7 * 0.8 , 2)}cm")


if __name__  == "__main__":
    main()

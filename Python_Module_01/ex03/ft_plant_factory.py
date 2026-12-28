class Plant :
    def __init__(self , name : str , age : int , height : float):
        self.name = name
        self.ageInDays = age
        self.height = height
    def show(self):
        print(f"{self.name}: {round(self.height , 1)}cm, {self.ageInDays} days old")
    def grow(self):
        self.height += 0.8
    def age(self):
        self.ageInDays += 1
   

def main():
    print("=== Plant Factory Output ===")
    p1 = Plant("Rose" , 30, 25.0)
    p2 = Plant("Oak", 200 , 365.0)
    p3 = Plant("Cactus", 5 , 90.0)
    p4 = Plant("Sunflower", 80 , 45.0)
    p5 = Plant("Fern", 15 , 120.0)
    plants= [p1 , p2 , p3 , p4 ,p5]
    for i in range(5):
        print("Created: ",end="")
        plants[i].show()

if __name__ == "__main__":
    main()

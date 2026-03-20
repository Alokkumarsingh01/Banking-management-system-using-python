class rectangle:
    
  def __init__(self,height,width):#this is a constructor 
    print(f"a rectangle is created with height: {height} and width: {width}")
    self.height = height
    self.width = width
             

    def set_dimensions(self,height,width):
          self.height = height
          self.width = width

    def area(self):
         return self.height * self.width

    def perimeters(self) :
         return 2*(self.height + self.width)

#creating the object
              
result1 = rectangle(4,3)
result2 = rectangle(5,7)
result3 = rectangle(2,8)


# h = int (input("Enter the height of the rectanle:-"))
# w = int (input("Enter the width of the rectanle:-"))


# result.set_dimensions(h,w)
# print("the height and width of the rectangle:",result.height , result.width)

# print("this is the area of the rectangle",result.area())
# print("this is the perimeters of the rectangle",result.perimeters())






















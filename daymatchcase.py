#find the day using match cas.............?

day = int(input("enter the day undar 1-7:-"))


match day :
    case 1:
          print("Monday....")
    case 2:
          print("Tuesday....")
    case 3:
          print("Wednesday....") 
    case 4:
            print("Thursday....")
    case 5:
            print("Friday....")
    case 6:
            print("Saturday....")
    case 7:
            print("Sunady....")
    case _:
            print("oops!!!!!!!!!!!!! invalid input please try again....")



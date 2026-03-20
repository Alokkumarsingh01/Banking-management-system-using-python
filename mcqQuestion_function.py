# this question is in pass by value

#x = 50
#def func(x):
#    x = 2 
#    func(x)

#print('x is now',x)

def say(message , times = 1): 
    print(message * times )
say('hello')
say('world',5)    
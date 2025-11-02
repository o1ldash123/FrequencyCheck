#print out the test dictionary
# ask the user for a value to search for
# use a loop to search through the dictionary
# print the frequency #
import random
def frequency(val , testval): 
   freq = 0
   for key in testval :
      if testDict[key] == val :
         freq +=1
   return '{val} has a frequency  of : {freq}'.format(val = val , freq =freq)
   



testDict = {'codingal': random.randint(1 ,10), 'is': random.randint(1 ,10), 'fun': random.randint(1 ,10), 'and': random.randint(1 ,10), 'educational': random.randint(1 ,10), 'Best' :6 , 'for':2 , 'coding' : 3}

print('The dictionary is : ' , testDict)
choice = int(input('Enter a value to search for between 1 and 10 and it will find the frequency of that number : '))
if choice <1 or choice >10 :
   print('Invalid choice')
print(frequency(choice , testDict))
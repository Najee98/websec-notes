#print('hello')
#print('what is your name')
#myName = input()

#if myName == 'banana':
#    print('hello ' + myName)
#else:
#    print('hello no banana')
#print('the length of your name is ')
#print(len(myName))

#while True:
#    print('what is yout age?')
#    myAge = input()
#    age = int(myAge)

#    if age > 10:
#        continue;

#    if age <= 10:
#        print('fuck the fuck off')
#    if age == 1:
#            break;
#    age = age + 1
    
#here ends the first lesson of misery

#(5 < 6) and (6 > 7)

def hello(n):
    print('i is ' + str(n))

def getAnswer(answerNumber):
    if answerNumber == 1:
        return 'It is certain'
    elif answerNumber == 2:
        return 'It is decidedly so'
    elif answerNumber == 3:
        return 'Yes'
    elif answerNumber == 4:
        return 'Reply hazy try again'
    elif answerNumber == 5:
        return 'Ask again later'
    elif answerNumber == 6:
        return 'Concentrate and ask again'
    elif answerNumber == 7:
        return 'My reply is no'
    elif answerNumber == 8:
        return 'Outlook not so good'
    elif answerNumber == 9:
        return 'Very doubtful'

testlist = [1,2,3,4,5]


for i in testlist:
    if testlist[i] <= 5:
        print(testlist[i])
    else:
        print('seems like were done here.')
        break;


for i in range(0, 10):
    print(getAnswer(i))
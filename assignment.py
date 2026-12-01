# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

LinkedList = []
FirstNode = -1
FirstEmpty = 0


# Exercise 1
def Initialise():
    # Write your code here
    global LinkedList, FirstEmpty, FirstNode
    LinkedList = []
    for x in range(10):
        LinkedList.append([-1, x + 1])
    LinkedList[9][1] = -1
    FirstEmpty = 0
    FirstNode = -1
    pass


def IsEmpty():
    # Write your code here
    if FirstNode == -1:
        return True
    return False
    pass


def IsFull():
    # Write your code here
    if FirstEmpty == -1:
        return True
    return False
    pass


def OutputNodes():
    # Write your code here
    global LinkedList, FirstNode
    try:
        if IsEmpty() == True:
            print("Linked list is empty")
        else:
            cur_pointer = FirstNode
            while cur_pointer != -1:
                print(LinkedList[cur_pointer][0])
                cur_pointer = LinkedList[cur_pointer][1]
    except:
        ("Error")
    pass


# Exercise 2
def InsertInOrder(Item):
    # Write your code here
    global LinkedList, FirstNode, FirstEmpty
    try:
        if IsFull() == True:
            return False
        NewNode = FirstEmpty
        FirstEmpty = LinkedList[NewNode][1]
        LinkedList[NewNode][0] = Item
        prev = -1
        cur = FirstNode
        while cur != -1 and LinkedList[cur][0] <= Item:
            prev = cur
            cur = LinkedList[cur][1]
        if prev == -1:
            LinkedList[NewNode][1] = FirstNode
            FirstNode = NewNode
        else:
            LinkedList[NewNode][1] = cur
            LinkedList[prev][1] = NewNode
        return True
    except:
        print("Error")
        return False
    pass


# Exercise 3
def Delete(Item):
    # Write your code here
    global LinkedList, FirstNode, FirstEmpty
    try:
        prev = -1
        cur = FirstNode
        while cur != -1 and LinkedList[cur][0] != Item:
            prev = cur
            cur = LinkedList[cur][1]
        if cur == -1:
            return False
        if prev == -1:
            FirstNode = LinkedList[cur][1]
        else:
            LinkedList[prev][1] = LinkedList[cur][1]
        LinkedList[cur][0] = -1
        LinkedList[cur][1] = FirstEmpty
        FirstEmpty = cur
        return True
    except:
        print("error")
        return False
    pass


# Exercise 4
def LoadFromFile(FileName):
    # Write your code here
    Initialise()
    count = 0
    try:
        File = open(FileName, "r")
        Line = File.readline().strip()
        while Line != "":
            if InsertInOrder(int(Line)) == True:
                count = count + 1
            Line = File.readline().strip()
        File.close()
    except:
        print("File not found")
        return -1
    return count
    pass


# Exercise 5
def Reverse():
    # Write your code here
    global LinkedList, FirstNode
    prev = -1
    cur = FirstNode
    while cur != -1:
        Nextnode = LinkedList[cur][1]
        LinkedList[cur][1] = prev
        prev = cur
        cur = Nextnode
    FirstNode = prev
    pass

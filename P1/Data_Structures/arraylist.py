class ArrayList:
    def __init__(self, capacity=10): #-------memory allocation, the capacity is 10 (so meaning the array can contain 10 data originally)
        self.capacity = capacity
        self.size = 0
        self.data = [None] * self.capacity

    def resize(self):   #---------mag resize sha if full na ang array, it will double (so based from this, from 10, it can contain 20 data and up)
        new_capacity = self.capacity * 2
        new_data = [None] * new_capacity

        for i in range(self.size):
            new_data[i] = self.data[i]

        self.data = new_data
        self.capacity = new_capacity


    def add(self, element):  #-----------this is responsible for adding tracks in the array. this method/function will be called later on sa library manager
        if self.size == self.capacity:
            self.resize()

        self.data[self.size] = element
        self.size += 1

    def insert(self, index, element): #-----------this one, ang user ang mag input kung asa niya gusto i-insert ang isa ka kanta(using index), but i think mas applicable ni siya sa playlist or queue pero i'll still  put it here
        if index < 0 or index > self.size:
            return False

        if self.size == self.capacity:
            self.resize()

        # shift to the right manually
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = element
        self.size += 1
        return True

    def remove_at(self, index):
        if index < 0 or index >= self.size:
            return False

        # shift left manually
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]

        self.data[self.size - 1] = None
        self.size -= 1
        return True

    def get(self, index):
        if index < 0 or index >= self.size:
            return None
        return self.data[index]

    def set(self, index, value):
        if index < 0 or index >= self.size:
            return False
        self.data[index] = value
        return True

    def bubble_sort(self, compare_func):
        # compare_func(a, b) returns True if a > b
        for i in range(self.size):
            for j in range(0, self.size - i - 1):
                if compare_func(self.data[j], self.data[j+1]):
                    temp = self.data[j]
                    self.data[j] = self.data[j+1]
                    self.data[j+1] = temp

    def length(self):
        return self.size

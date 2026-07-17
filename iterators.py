class MyIterator:
    def __init__(self, data):
        self.data = data

        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]

            self.index += 1

            return result
        else:
            raise StopIteration


numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
iterator = MyIterator(numbers_list)

for item in iterator:
    print(item)

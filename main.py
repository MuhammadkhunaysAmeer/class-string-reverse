

class Reverse:
    def __init__(self, input_string):
        self.input_string = input_string

    def reverse(self):
        return self.input_string[::-1]


test_string = "Hello"
reverse_instance = Reverse(test_string)
print(reverse_instance.reverse())

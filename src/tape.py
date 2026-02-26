class Tape:

    def __init__(self, input_string, blank_symbol="_"):
        self.tape = list(input_string)
        self.blank = blank_symbol
        self.head = 0

    def read(self):
        if self.head >= len(self.tape):
            return self.blank
        return self.tape[self.head]

    def write(self, symbol):
        if self.head >= len(self.tape):
            self.tape.append(self.blank)

        self.tape[self.head] = symbol

    def move(self, direction):
        if direction == "R":
            self.head += 1

        elif direction == "L":
            if self.head > 0:
                self.head -= 1

        elif direction == "S":
            pass

    def get_tape(self):
        return "".join(self.tape)

    def get_head_position(self):
        return self.head
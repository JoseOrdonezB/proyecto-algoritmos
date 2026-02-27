class Tape:
    def __init__(self, input_string, blank_symbol="_"):
        self.blank = blank_symbol
        self.tape = list(input_string) if input_string else [blank_symbol]
        self.head = 0

    def _ensure_position(self):
        while self.head >= len(self.tape):
            self.tape.append(self.blank)
        while self.head < 0:
            self.tape.insert(0, self.blank)
            self.head += 1

    def read(self):
        self._ensure_position()
        return self.tape[self.head]

    def write(self, symbol):
        self._ensure_position()
        self.tape[self.head] = symbol

    def move(self, direction):
        if direction == "R":
            self.head += 1
        elif direction == "L":
            self.head -= 1
        elif direction in ["S", "-"]:
            pass
        else:
            raise ValueError(f"Movimiento inválido: {direction}")
        self._ensure_position()

    def get_tape(self):
        return "".join(self.tape).rstrip(self.blank)

    def visualize(self):
        self._ensure_position()
        tape_str = "".join(self.tape)
        head_line = " " * self.head + "^"
        return f"{tape_str}\n{head_line}"

    def get_head(self):
        return self.head
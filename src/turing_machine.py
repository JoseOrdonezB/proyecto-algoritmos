from src.tape import Tape


class TuringMachine:

    def __init__(self, states, transitions, start_state, accept_state, blank="_"):
        self.states = states
        self.transitions = transitions
        self.start_state = start_state
        self.accept_state = accept_state
        self.blank = blank

        self.current_state = start_state
        self.tape = None

    def load_input(self, input_string):
        self.tape = Tape(input_string, self.blank)
        self.current_state = self.start_state

    def step(self):

        if self.tape is None:
            raise RuntimeError("La máquina no tiene cinta cargada.")

        symbol = self.tape.read()
        key = (self.current_state, symbol)

        if key not in self.transitions:
            return False

        new_state, write_symbol, move = self.transitions[key]

        self.tape.write(write_symbol)
        self.tape.move(move)
        self.current_state = new_state

        return True

    def run(self, max_steps=100000):

        if self.tape is None:
            raise RuntimeError("Debe cargar una entrada antes de ejecutar la máquina.")

        step = 0

        while self.current_state != self.accept_state and step < max_steps:

            if not self.step():
                break

            step += 1

        if step >= max_steps:
            print("Se alcanzó el límite máximo de pasos.")

        return self.tape.get_tape()
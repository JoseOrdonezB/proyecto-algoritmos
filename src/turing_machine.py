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
        self.step_count = 0

    def load_input(self, input_string):
        self.tape = Tape(input_string, self.blank)
        self.current_state = self.start_state
        self.step_count = 0

    def step(self):
        symbol = self.tape.read()
        key = (self.current_state, symbol)
        if key not in self.transitions:
            return False
        new_state, write_symbol, move = self.transitions[key]
        self.tape.write(write_symbol)
        self.tape.move(move)
        self.current_state = new_state
        self.step_count += 1
        return True

    def run(self, max_steps=10000, verbose=False):
        while self.current_state != self.accept_state and self.step_count < max_steps:
            if verbose:
                print(f"Step {self.step_count}: State={self.current_state}")
                print(self.tape.visualize())
            if not self.step():
                if verbose:
                    print("No hay transición definida para la configuración actual.")
                break
        if self.step_count >= max_steps:
            print("Se alcanzó el límite máximo de pasos.")
        if verbose:
            print("Configuración final:")
            print(f"Step {self.step_count}: State={self.current_state}")
            print(self.tape.visualize())
        return self.tape.get_tape()
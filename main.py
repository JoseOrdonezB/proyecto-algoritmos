from src.parser import parse_machine
from src.turing_machine import TuringMachine

def main():
    config = parse_machine("machine.txt")
    tm = TuringMachine(
        states=config["states"],
        transitions=config["transitions"],
        start_state=config["start_state"],
        accept_state=config["accept_state"],
        blank=config["blank"]
    )

    user_input = input("Ingrese un número en unario (ej: 111 para 3): ")
    tm.load_input(user_input)

    final_tape = tm.run(max_steps=10000, verbose=False)

    result_unary = "".join(c for c in final_tape if c == "1")
    print("\nResultado Fibonacci")
    print("-------------------")
    print("Unario:", result_unary)
    print("Decimal:", len(result_unary))

if __name__ == "__main__":
    main()
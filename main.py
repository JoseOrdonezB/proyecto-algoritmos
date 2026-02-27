from src.parser import parse_machine
from src.turing_machine import TuringMachine


def main():

    config = parse_machine("machine.txt")

    tm = TuringMachine(
        config["states"],
        config["transitions"],
        config["start_state"],
        config["accept_state"],
        config["blank"]
    )

    user_input = input("Entrada en unario: ")

    tm.load_input(user_input)

    final_tape = tm.run()

    # limpiar cinta (quedarse solo con 1)
    result_unary = "".join(c for c in final_tape if c == "1")

    print("\nResultado Fibonacci")
    print("-------------------")
    print("Unario:", result_unary)
    print("Decimal:", len(result_unary))


if __name__ == "__main__":
    main()
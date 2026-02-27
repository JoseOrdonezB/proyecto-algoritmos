def parse_machine(file_path):
    states = []
    input_alphabet = []
    tape_alphabet = []
    blank = None
    start_state = None
    accept_state = None
    transitions = {}

    reading_transitions = False

    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            if line.startswith("states:"):
                states = [s.strip() for s in line.split(":", 1)[1].split(",")]

            elif line.startswith("input_alphabet:"):
                input_alphabet = [s.strip() for s in line.split(":", 1)[1].split(",")]

            elif line.startswith("tape_alphabet:"):
                tape_alphabet = [s.strip() for s in line.split(":", 1)[1].split(",")]

            elif line.startswith("blank:"):
                blank = line.split(":", 1)[1].strip()

            elif line.startswith("start_state:"):
                start_state = line.split(":", 1)[1].strip()

            elif line.startswith("accept_state:"):
                accept_state = line.split(":", 1)[1].strip()

            elif line.startswith("transitions:"):
                reading_transitions = True
                continue

            elif reading_transitions:
                if "->" not in line:
                    continue

                left, right = line.split("->")
                left_parts = [x.strip() for x in left.split(",")]
                right_parts = [x.strip() for x in right.split(",")]

                if len(left_parts) != 2 or len(right_parts) != 3:
                    raise ValueError(f"Transición mal formada: {line}")

                state, symbol = left_parts
                new_state, write_symbol, move = right_parts

                # aceptar R, L o - (quedarse)
                if move not in ["R", "L", "S", "-"]:
                    raise ValueError(f"Movimiento inválido en transición: {line}")

                transitions[(state, symbol)] = (new_state, write_symbol, move)

    # Validaciones básicas
    if not states:
        raise ValueError("No se definieron estados")
    if start_state is None:
        raise ValueError("No se definió start_state")
    if accept_state is None:
        raise ValueError("No se definió accept_state")
    if blank is None:
        raise ValueError("No se definió símbolo blank")

    return {
        "states": states,
        "input_alphabet": input_alphabet,
        "tape_alphabet": tape_alphabet,
        "blank": blank,
        "start_state": start_state,
        "accept_state": accept_state,
        "transitions": transitions
    }
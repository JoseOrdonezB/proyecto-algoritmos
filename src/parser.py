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
                states = [s.strip() for s in line.split(":")[1].split(",")]

            elif line.startswith("input_alphabet:"):
                input_alphabet = [s.strip() for s in line.split(":")[1].split(",")]

            elif line.startswith("tape_alphabet:"):
                tape_alphabet = [s.strip() for s in line.split(":")[1].split(",")]

            elif line.startswith("blank:"):
                blank = line.split(":")[1]

            elif line.startswith("start_state:"):
                start_state = line.split(":")[1]

            elif line.startswith("accept_state:"):
                accept_state = line.split(":")[1]

            elif line.startswith("transitions:"):
                reading_transitions = True

            elif reading_transitions:
                left, right = line.split("->")

                state, symbol = left.split(",")
                new_state, write_symbol, move = right.split(",")

                transitions[(state.strip(), symbol.strip())] = (
                    new_state.strip(),
                    write_symbol.strip(),
                    move.strip()
                )

    return {
        "states": states,
        "input_alphabet": input_alphabet,
        "tape_alphabet": tape_alphabet,
        "blank": blank,
        "start_state": start_state,
        "accept_state": accept_state,
        "transitions": transitions
    }
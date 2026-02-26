from src.parser import parse_machine

machine_data = parse_machine("machine.txt")

print("Estados: " , machine_data["states"])
print("Transiciones: " , machine_data["transitions"])
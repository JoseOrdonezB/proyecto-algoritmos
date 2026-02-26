from src.parser import parse_machine
from src.tape import Tape

tape = Tape("111")

print("Cinta inicial:", tape.get_tape())
print("Cabeza:", tape.get_head_position())

print("Leer símbolo:", tape.read())

tape.move("R")
print("Mover derecha -> cabeza:", tape.get_head_position())

tape.write("X")
print("Escribir X")

print("Cinta final:", tape.get_tape())
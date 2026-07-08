from qiskit.quantum_info import SparsePauliOp
from qiskit.synthesis import SuzukiTrotter
from qiskit.circuit import Parameter

time = 11.0
t = Parameter("t")

# Define H = XXX + ZZZ
H = SparsePauliOp.from_list([("XXX", 1.0), ("ZZZ", 1.0)])

# Numeric evolution
suzuki = SuzukiTrotter(order=1, reps=1)
U1 = suzuki.synthesize(H * time)
print(U1)

# Symbolic evolution: bind before synthesis if the synthesis path does not support Parameters directly
U2 = suzuki.synthesize(H * time)
print(U2)

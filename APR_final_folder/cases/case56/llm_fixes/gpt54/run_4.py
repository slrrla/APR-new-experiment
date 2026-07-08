from qiskit.opflow import X, Z, Suzuki

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

U = Suzuki(reps=1, order=1).convert(time * H)
print(U)

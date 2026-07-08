from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
t = Parameter('t')

# Hamiltonian
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric evolution works
U1 = Suzuki(reps=1, order=1).convert(time * H)
print(U1)

# Safe parameter workflow for Terra 0.36.0:
# bind the scalar first, then call Suzuki.convert on the numeric operator
param_values = {t: time}
bound_time = param_values[t]

U2_t = Suzuki(reps=1, order=1).convert(bound_time * H)
print(U2_t)


from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

t = Parameter('t')
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

def suzuki_evolution(time_value):
    return Suzuki(reps=1, order=1).convert(float(time_value) * H)

U_at_11 = suzuki_evolution(11.0)
print(U_at_11)
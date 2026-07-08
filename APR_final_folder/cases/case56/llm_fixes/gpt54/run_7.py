U2 = Suzuki(1, order=1).convert(t * H)


U2.bind_parameters({t: time})


H = (X^X^X) + (Z^Z^Z)


U1 = Suzuki(1, order=1).convert(time * H)


t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t:time})


from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
t = Parameter("t")

# Hamiltonian
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric evolution works directly
U1 = Suzuki(reps=1, order=1).convert(time * H)
print(U1)

# Build a parameterized operator expression first
H_param = t * H

# Bind the parameter on the operator expression BEFORE Suzuki conversion
H_bound = H_param.bind_parameters({t: time})
U2_t = Suzuki(reps=1, order=1).convert(H_bound)
print(U2_t)
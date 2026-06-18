from qiskit.circuit import QuantumCircuit, Parameter
   from qiskit.circuit.library import EfficientSU2

   circuit = EfficientSU2(1)  # Create a circuit with 1 qubit
   x = Parameter("x")          # Define a parameter

   # Perform the assignment to global_phase after evaluating the parameter's value
   circuit.global_phase = 0.001  # Set a numerical value directly for global phase

   print(circuit.parameters)   # Print the parameters in the circuit
   print(circuit.global_phase)  # Print the assigned global phase

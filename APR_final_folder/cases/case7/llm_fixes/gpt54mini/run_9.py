from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit.controlledgate import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')

# Build GHZ gate
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()

# Add one control
cghz = ghz.control(1)

# Use the controlled GHZ on 4 qubits
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        # Build a replacement DAG that preserves the full controlled operation
        replacement = DAGCircuit()
        for qreg in dag.qregs.values():
            replacement.add_qreg(qreg)

        # Re-apply the same controlled gate on the same qubits
        replacement.apply_operation_back(
            node.op,
            node.qargs,
            node.cargs
        )

        dag.substitute_node_with_dag(node, replacement)

print("\nAfter substitution:")
print(dag_to_circuit(dag))
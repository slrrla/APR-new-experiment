unctl_dag.apply_operation_back(
    node.op.base_gate,
    node.qargs[node.op.num_ctrl_qubits:],
    node.op.params
)


from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Build GHZ gate
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# 4-qubit circuit: 1 control + 3 target qubits
qr = QuantumRegister(4, 'qr')
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        num_ctrl = node.op.num_ctrl_qubits
        target_qargs = node.qargs[num_ctrl:]

        # Build a replacement DAG containing only the uncontrolled base gate
        replacement = DAGCircuit()
        replacement.add_qreg(QuantumRegister(len(target_qargs), "q"))

        # Map the base gate onto the replacement DAG qubits
        replacement.apply_operation_back(
            node.op.base_gate,
            replacement.qubits,
            node.op.params
        )

        print("Replacement subcircuit:")
        print(dag_to_circuit(replacement))

        # Substitute the controlled gate node with the base gate DAG
        dag.substitute_node_with_dag(node, replacement)

print("Transformed circuit:")
print(dag_to_circuit(dag))
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit.controlledgate import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')

ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        # Build a replacement DAG containing only the base gate on the target qubits
        replacement_dag = DAGCircuit()

        # Add the same quantum registers needed for the target gate placement
        # Use only the qubits that the base gate acts on
        target_qargs = node.qargs[node.op.num_ctrl_qubits:]

        # Create a minimal register for the replacement DAG
        base_qr = QuantumRegister(len(target_qargs), "base")
        replacement_dag.add_qreg(base_qr)

        # Apply the base gate to the replacement DAG
        replacement_dag.apply_operation_back(
            node.op.base_gate,
            base_qr[:],
            node.op.base_gate.params
        )

        print("\nReplacement subcircuit:")
        print(dag_to_circuit(replacement_dag))

        # Substitute the controlled gate node with the replacement DAG
        dag.substitute_node_with_dag(node, replacement_dag)

print("\nTransformed circuit:")
print(dag_to_circuit(dag))

from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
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
        # number of control qubits
        n_ctrl = node.op.num_ctrl_qubits
        base_gate = node.op.base_gate

        # Build a small QuantumCircuit that uses the same registers as the parent DAG.
        # This ensures the qubit/register objects match the DAG's qregs.
        unctl_circ = QuantumCircuit(*dag.qregs.values())

        # Map the target qubits (skip control qubits) from the DAG node to qubits in unctl_circ.
        target_qubits = []
        for q in node.qargs[n_ctrl:]:
            # q is a Qubit object that refers to a register and index
            # Find the corresponding Qubit object in unctl_circ (same register object and index).
            mapped_q = next(qb for qb in unctl_circ.qubits if qb.register is q.register and qb.index == q.index)
            target_qubits.append(mapped_q)

        # Append the base gate to the small circuit using the mapped qubits and parameters
        unctl_circ.append(base_gate, target_qubits, [])

        # Convert small circuit to DAG and substitute the node in the parent DAG
        unctl_dag = circuit_to_dag(unctl_circ)
        dag.substitute_node_with_dag(node, unctl_dag)

print("Transformed circuit (controlled gates replaced by base gate bodies):")
print(dag_to_circuit(dag))

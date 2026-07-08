
from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,   # <-- correct preparation basis
    # Pauli6PreparationBasis  # <-- optional alternative
)
from qiskit.providers.aer import AerSimulator
from qiskit.test.mock import FakeParis

backend = AerSimulator.from_backend(FakeParis())

circ = QuantumCircuit(1, 1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),   # <-- fixed
    # you can leave measurement_qubits/preparation_qubits as None to auto-select
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Now both modes work
experiment = tomo.run(analysis=True, backend=backend).block_for_results()

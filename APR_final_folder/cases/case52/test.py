# intent: bottom.tensor(top, inplace=True) on a circuit with ancillas must NOT duplicate ancillas
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.circuit import AncillaRegister

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # Execute the MUT for side effects / import availability check.
        runpy.run_path(MUT)

        # Reproduce the scenario from the issue using the same APIs as the script.
        bell = QuantumCircuit(2)
        bell.h(0)
        bell.cx(0, 1)

        c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
        self.assertEqual(len(c.ancillas), 2)

        # inplace=True must NOT double the ancillas (the bug doubled them to 4).
        c.tensor(bell, inplace=True)
        self.assertEqual(len(c.ancillas), 2)

        # inplace=False must also keep exactly the relevant ancillas.
        c2 = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
        d = c2.tensor(bell, inplace=False)
        self.assertEqual(len(d.ancillas), 2)
        self.assertEqual(len(c2.ancillas), 2)

if __name__ == '__main__':
    unittest.main(argv=[''])

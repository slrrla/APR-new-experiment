
def add_register(self, register):
    # guard: if this exact register object already added, do nothing
    if any(register is r for r in self.qregs + self.cregs + getattr(self, "_ancilla_registers", [])):
        return
    # existing add_register implementation continues here...
    ...

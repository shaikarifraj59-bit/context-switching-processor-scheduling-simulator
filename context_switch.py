
# STEP 5: REGISTER CONTEXT SAVE AND RESTORE

class RegisterContext:

    def __init__(self, pid):

        self.pid = pid

        # Initialize CPU registers
        self.PC = 1000
        self.SP = 5000
        self.R1 = 0
        self.R2 = 0

    # Save register values
    def save_context(self):

        self.saved_registers = {
            "PC": self.PC,
            "SP": self.SP,
            "R1": self.R1,
            "R2": self.R2
        }

        print("\nContext saved for", self.pid)

    # Restore register values
    def restore_context(self):

        self.PC = self.saved_registers["PC"]
        self.SP = self.saved_registers["SP"]
        self.R1 = self.saved_registers["R1"]
        self.R2 = self.saved_registers["R2"]

        print("\nContext restored for", self.pid)

    # Display register values
    def display_registers(self):

        print("\nRegister Values for", self.pid)
        print("PC =", self.PC)
        print("SP =", self.SP)
        print("R1 =", self.R1)
        print("R2 =", self.R2)


# Create register contexts
P1 = RegisterContext("P1")
P2 = RegisterContext("P2")
P3 = RegisterContext("P3")


if __name__ == "__main__":

    print("===== CPU CONTEXT SWITCHING =====")

    # Change P1 register values
    P1.PC = 1200
    P1.R1 = 10
    P1.R2 = 20

    # Save P1 context
    P1.save_context()

    # Change P1 values temporarily
    P1.PC = 2000
    P1.R1 = 50

    print("\nBefore restoring P1:")
    P1.display_registers()

    # Restore P1 context
    P1.restore_context()

    print("\nAfter restoring P1:")
    P1.display_registers()

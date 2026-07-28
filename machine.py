# Word RAM emulator
# Word RAM machine file

# machine constants
# w: word size (memory consists of up to 2^w w-bit addressable registers containing unsigned w-bit integers)
w = 8
# use this to quickly check whether an integer can be used, mostly as a safety measure
allowed = [int(i) for i in range(0, 2**w)]

class Machine:
    def __init__(self, w):
        # when Machine instance is created, init the memory array
        self.w = w
        self.memory = [0] * (2 ** self.w)
        self.reg_count = 16
        self.registers = [0] * self.reg_count

    # check syntax for machine instructions and handle exceptions
    def check(self, input_value, input_type):
        # check that the input is an integer
        if not isinstance(input_value, int):
            print("error: input is not an integer")
            return 1
        # check that the input_type makes sense
        elif input_type not in ["integer", "register", "address"]:
            print("error: undefined input_type")
            return 1
       # check that the input is a machine sized integer
        elif input_value < 0 or input_value > 2**w-1:
            print(f"error: input is not a machine number [0, {2**w-1}]")
            return 1

        # call to check() is correctly formatted
        # input_value is a machine number, so only need to check that we are not
        # trying to access a register that is out of range
        if input_type == "register":
            if input_value >= 16:
                print(f"error: register {input_value} does not exist")
                return 1
            else:
                pass
        # if all checks have passed, the instruction is allowed to be run
        return 0

    #### BEGIN: DATA MOVEMENT
  
    # load the contents of a memory address into a register
    def load(self, reg_a, address):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(address, "address") != 0:
            # check() will already print an error message to console;
            # return 1 to indicate an error has occurred
            return 1

        # put the contents at the given address into the specified register
        self.registers[reg_a] = self.memory[address]
        print(f"[r{reg_a}] = {self.registers[reg_a]}")

    # load a machine-sized integer into a register
    def loadi(self, reg_a, integer):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(integer, "integer") != 0:
            return 1
        
        self.registers[reg_a] = int(integer)
        print(f"[r{reg_a}] = {integer}")

    # store the contents of register b at the memory address in register a
    def store(self, reg_a, reg_b):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0:
            return 1 

        contents = self.registers[reg_b]
        destination = self.registers[reg_a]

        self.memory[destination] = contents
        print(f"[{destination}] = {contents}")
    
    #### END: DATA MOVEMENT 
    #### BEGIN: ARITHMETIC OPEERATIONS
   
    # add the contents of registers b and c, and store the result in register a
    def add(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # we use addition mod 2^w in case the numbers are too big
        # (meaning, not machine sized)
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 + addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def sub(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # we use subtraction mod 2^w - 1 in case the numbers are too big
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 - addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def mul(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # we use multiplcation mod 2^w - 1 in case the numbers are too big
        factor1 = self.registers[reg_b]
        factor2 = self.registers[reg_c]
        result = int((factor1 * factor2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def div(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # we use division mod 2^w in case the numbers are too big
        dividend = self.registers[reg_b]
        divisor = self.registers[reg_c]
        result = int((dividend // divisor) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")
    
    #### END: ARITHMETIC OPERATIONS
    #### BEGIN: BITWISE OPPERATIONS

    #### END: BITWISE OPERATIONS
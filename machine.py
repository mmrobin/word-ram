# Word RAM emulator
# Word RAM machine file

# machine constants
# w: word size (memory consists of up to (2^w - 1) w-bit addressable registers containing unsigned w-bit integers)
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

    # check syntax for machine instructions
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
            if input_value < 16:
                pass:
            else:
                return 1
        return 0

    #### BEGIN: DATA MOVEMENT
  
    # load the contents of a memory address into a register
    def load(self, reg_a, address):
        # check if the numbers used are allowed
        if reg_a > self.reg_count: 
            print(f"Error: register {reg_a} is not allowed")
        elif address not in allowed:
            print(f"Error: memory address {address} is not allowed")
        else:
            pass

        # put the contents at the given address into the specified register
        self.registers[reg_a] = self.memory[address]
        print(f"[r{reg_a}] = {self.registers[reg_a]}")

    # load a machine-sized integer into a register
    def loadi(self, reg_a, integer):
        # check allowed
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        else:
            pass

        self.registers[reg_a] = int(integer)
        print(f"[r{reg_a}] = {integer}")

    # store the contents of register b at the memory address in register a
    def store(self, reg_a, reg_b):
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        elif reg_b > self.reg_count:
            print(f"Error: register {reg_b} is not allowed")
        else:
            pass

        contents = self.registers[reg_b]
        destination = self.registers[reg_a]

        self.memory[destination] = contents
        print(f"[{destination}] = {contents}")
    
    #### END: DATA MOVEMENT 
    #### BEGIN: ARITHMETIC OPEERATIONS
   
    # add the contents of registers b and c, and store the result in register a
    def add(self, reg_a, reg_b, reg_c):
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        elif reg_b > self.reg_count:
            print(f"Error: register {reg_b} is not allowed")
        elif reg_c > self.reg_count:
            print(f"Error: register {reg_c} is not allowed")

        # we use addition mod 2^w - 1 in case the numbers are too big
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 + addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def sub(self, reg_a, reg_b, reg_c):
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        elif reg_b > self.reg_count:
            print(f"Error: register {reg_b} is not allowed")
        elif reg_c > self.reg_count:
            print(f"Error: register {reg_c} is not allowed")

        # we use subtraction mod 2^w - 1 in case the numbers are too big
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 - addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def mul(self, reg_a, reg_b, reg_c):
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        elif reg_b > self.reg_count:
            print(f"Error: register {reg_b} is not allowed")
        elif reg_c > self.reg_count:
            print(f"Error: register {reg_c} is not allowed")

        # we use multiplcation mod 2^w - 1 in case the numbers are too big
        factor1 = self.registers[reg_b]
        factor2 = self.registers[reg_c]
        result = int((factor1 * factor2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

    def div(self, reg_a, reg_b, reg_c):
        if reg_a > self.reg_count:
            print(f"Error: register {reg_a} is not allowed")
        elif reg_b > self.reg_count:
            print(f"Error: register {reg_b} is not allowed")
        elif reg_c > self.reg_count:
            print(f"Error: register {reg_c} is not allowed")

        # we use division mod 2^w - 1 in case the numbers are too big
        dividend = self.registers[reg_b]
        divisor = self.registers[reg_c]
        result = int((dividend // divisor) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")
    
    #### END: ARITHMETIC OPERATIONS
    #### BEGIN: BITWISE OPPERATIONS

    #### END: BITWISE OPERATIONS
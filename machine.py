# Word RAM simulator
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

    # call the "check" method on each input to ensure instructions
    # are properly formatted (helps with correctness)
    # check syntax for machine instructions and handle exceptions
    # semantic back end (does this command make sense?)
    def check(self, input_value, input_type):
        # check that the input is an integer
        try:
            input_value = int(input_value)
        except:
            print(f"error: input {input_value} is not an integer")
            return 1
        # if check does not return 1, we can cast as integers without worry

        # check that the input_type makes sense
        if input_type not in ["integer", "register", "address"]:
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
        # receive instruction test
        print(f"DEBUG: core: received instruction LOAD {reg_a} {address}")

        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(address, "address") != 0:
            # check() will already print an error message to console;
            # return 1 to indicate an error has occurred
            return 1

        # cast args as integers
        # check() ensures we can do this
        reg_a = int(reg_a)
        address = int(address)
        # put the contents at the given address into the specified register
        self.registers[reg_a] = self.memory[address]
        print(f"[r{reg_a}] = {self.registers[reg_a]}")

        return 0
    
    # load a machine-sized integer into a register
    def loadi(self, reg_a, integer):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(integer, "integer") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        integer = int(integer)

        # put the specified (unsigned; machine-sized) integer into the register 
        self.registers[reg_a] = int(integer)
        print(f"[r{reg_a}] = {integer}")

        return 0

    # store the contents of register b at the memory address in register a
    def store(self, reg_a, reg_b):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0:
            return 1 

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)

        contents = self.registers[reg_b]
        destination = self.registers[reg_a]

        self.memory[destination] = contents
        print(f"[{destination}] = {contents}")

        return 0
     
    #### END: DATA MOVEMENT 
    #### BEGIN: ARITHMETIC OPEERATIONS
   
    # add the contents of registers b and c, and store the result in register a
    def add(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # we use addition mod 2^w in case the numbers are too big
        # (meaning, not machine sized)
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 + addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

        return 0
    
    def sub(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # we use subtraction mod 2^w - 1 in case the numbers are too big
        addend1 = self.registers[reg_b]
        addend2 = self.registers[reg_c]
        result = int((addend1 - addend2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

        return 0
    
    def mul(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # we use multiplcation mod 2^w in case the numbers are too big
        factor1 = self.registers[reg_b]
        factor2 = self.registers[reg_c]
        result = int((factor1 * factor2) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

        return 0
    
    def div(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # we use division mod 2^w in case the numbers are too big
        dividend = self.registers[reg_b]
        divisor = self.registers[reg_c]
        result = int((dividend // divisor) % (2**w))

        self.registers[reg_a] = result
        print(f"[r{reg_a}] = {result}")

        return 0
     
    #### END: ARITHMETIC OPERATIONS
    #### BEGIN: BITWISE OPPERATIONS

    # bitshift the value in register b by a number of places equal to the contents of register c
    # store the result in register a
    # this is not blazingly efficient, but works
    def bsl(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # convert the unsigned int in register b to binary
        reg_b_content = self.registers[reg_b]
        reg_b_bin = f"{reg_b_content:08b}"

        # mod contents of register c by word size
        reg_c_content = self.registers[reg_c]
        shift = reg_c_content % w

        # bit shift left by a number of places
        # equal to the contents of register c, mod w
        print(reg_b_bin)       
        result_bin = reg_b_bin[shift:] + "0" * shift
        print(result_bin)

        # store the result in register a as an unsigned int
        result_int = int(result_bin, 2)
        self.registers[reg_a] = result_int

        return 0

    # bitshift right
    # similar to bsl instruction, but shifted to the right
    def bsr(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        # convert the unsigned int in register b to binary
        reg_b_content = self.registers[reg_b]
        reg_b_bin = f"{reg_b_content:08b}"

        # mod contents of register c by word size
        reg_c_content = self.registers[reg_c]
        shift = reg_c_content % w
        print(f"shift = {reg_c_content} % {w} = {shift}")

        # bit shift right by a number of places
        # equal to the contents of register c, mod w
        print(reg_b_bin)       
        result_bin = "0" * shift + reg_b_bin[:w-shift]
        print(result_bin)

        # store the result in register a as an unsigned int
        result_int = int(result_bin, 2)
        self.registers[reg_a] = result_int

        return 0

    # bitwise logical AND
    # perform bitwise AND on contents of registers b and c
    # store the result in register a
    def land(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        reg_b_content = self.registers[reg_b]
        reg_c_content = self.registers[reg_c]

        reg_b_bin = f"{reg_b_content:0{w}b}"
        reg_c_bin = f"{reg_c_content:0{w}b}"

        result_bin = ""
        for i in range(0, w):
            if reg_b_bin[i] == "1" and reg_c_bin[i] == "1":
                new = 1
            else:
                new = 0
            result_bin += str(new)

        print(reg_b_bin)
        print(reg_c_bin)
        print(result_bin)

        result_int = int(result_bin, 2)

        # store the result in register a
        self.registers[reg_a] = result_int

        return 0

    # bitwise logical OR
    # perform bitwise OR on contents of registers b and c
    # store the result in register a
    def lor(self, reg_a, reg_b, reg_c):
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        reg_b_content = self.registers[reg_b]
        reg_c_content = self.registers[reg_c]

        reg_b_bin = f"{reg_b_content:0{w}b}"
        reg_c_bin = f"{reg_c_content:0{w}b}"

        result_bin = ""
        for i in range(0, w):
            if reg_b_bin[i] == "1" or reg_c_bin[i] == "1":
                new = 1
            else:
                new = 0
            result_bin += str(new)

        print(reg_b_bin)
        print(reg_c_bin)
        print(result_bin)

        result_int = int(result_bin, 2)

        # store the result in register a
        self.registers[reg_a] = result_int

        return 0

    # bitwise logical XOR
    # perform bitwise XOR on contents of registers b and c
    # store the result in register a
    def lxor(self, reg_a, reg_b, reg_c):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0 or self.check(reg_c, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)
        reg_c = int(reg_c)

        reg_b_content = self.registers[reg_b]
        reg_c_content = self.registers[reg_c]

        reg_b_bin = f"{reg_b_content:0{w}b}"
        reg_c_bin = f"{reg_c_content:0{w}b}"

        result_bin = ""
        for i in range(0, w):
            if reg_b_bin[i] != reg_c_bin[i]:
                new = 1
            else:
                new = 0
            result_bin += str(new)

        print(reg_b_bin)
        print(reg_c_bin)
        print(result_bin)

        result_int = int(result_bin, 2)

        # store the result in register a
        self.registers[reg_a] = result_int

        return 0

    # bitwise logical NOT
    # perform bitwise NOT on contents of registers b
    # store the result in register a
    def lnot(self, reg_a, reg_b):
        # check instruction
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)

        reg_b_content = self.registers[reg_b]

        reg_b_bin = f"{reg_b_content:0{w}b}"

        result_bin = ""
        for i in range(0, w):
            if reg_b_bin[i] == "0":
                new = 1
            else:
                new = 0
            result_bin += str(new)

        print(result_bin)

        result_int = int(result_bin, 2)
        # store the result in register a
        self.registers[reg_a] = result_int

        return 0

    #### END: BITWISE OPERATIONS
    #### BEGIN: CONTROL FLOW OPERATIONS
    def beq(self, reg_a, reg_b, label):
        # DEBUG: 
        print(f"DEBUG: core: received instruction BEQ {reg_a} {reg_b} {label}")

        # check instruction registers
        if self.check(reg_a, "register") != 0 or self.check(reg_b, "register") != 0:
            return 1

        # cast args as integers
        reg_a = int(reg_a)
        reg_b = int(reg_b)

        reg_a_content = self.registers[reg_a]
        reg_b_content = self.registers[reg_b]

        # two valid (non-error) return values
        # used to communicate with Controller
        if reg_a_content == reg_b_content:
            # return 0 if equal
            return 0
        else:
            # return 2 if not equal
            # do not branch; increment program counter
            return 2


class Controller:
    def __init__(self, core):
        # program counter: an unsigned integer
        self.pc = 0
        # program memory: a list of instructions
        # where index serves as label for instruction
        self.program_memory = []
        self.instruction_names = ["load", "loadi", "store",     # data movement
                                  "add", "sub", "mul", "div",   # arithmetic
                                  "bsl", "bsr",                 # bitshifts
                                  "and", "or", "xor", "not",    # bit logic
                                  "beq", "blt", "jmp"]          # control flow
        # hook the controller to the execution core
        self.core = core
        self.halt = False

    def load_program(self, program_path):
        # implement writes later
        # load the program file 
        try:
            program = open(program_path, "r")
        except:
            return 1

        # convert the file into instructions
        # then load those instructions into controller's program memory
        for instruction in program:
            instruction = instruction.strip()
            self.program_memory.append(instruction)

        return 0

    def run(self):
        # control flow for the machine
        # fetch instructions from the program memory and execute them
        # run in a loop
        while self.halt == False:
            try:
               current_instruction = self.program_memory[self.pc]
            except:
                print(f"DEBUG: {self.pc}: end of program memory reached; halting...")
                self.halt = True
                return 0

            # decode and execute the instruction
            execute_status = self.execute(current_instruction)
            # check execution status of instruction from core
            if execute_status != 0:
                print(f"DEBUG: {self.pc}: core returned status {execute_status}; halting...")
                self.halt = True
            else:
                pass

    def execute(self, instruction):
        # syntactic front end (does this look like a command?)
        # the check() method in the core does a lot of the work
        # for instructions that get passed to it
        tokens = instruction.split(" ")
        print(tokens)
        inst = tokens[0].lower()

        if inst not in self.instruction_names:
            print(f"error: unrecognized instruction {inst}: aborting")
            return 1
        else:
            # for convenience
            # all valid instructions begin with an instruction name and are followed by arguments
            args = tokens[1:]

        match inst:
            #### BEGIN: CORE INSTRUCTIONS

            # EXAMPLE: load instruction works properly
            # modify as appropriate for other instructions
            case "load":
                expect = 2
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.load(args[0], args[1])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1
                        
            case "loadi":
                expect = 2
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.loadi(args[0], args[1])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "store":
                expect = 2
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.store(args[0], args[1])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "add":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.add(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "sub":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.sub(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "mul":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.mul(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "div":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.div(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "bsl":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.bsl(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "bsr":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.bsr(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "land":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.land(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "lor":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.lor(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "lxor":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.lxor(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            case "lnot":
                expect = 2
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.lnot(args[0], args[1])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # increment the program counter
                        self.pc += 1
                        return 0
                    else:
                        # core prints errors to console
                        # do NOT increment program counter
                        return 1

            #### END: CORE INSTRUCTIONS
            #### BEGIN: CONTROL FLOW INSTRUCTIONS
            
            # the following instruction doesn't require passing args
            # so we need to lex/parse correctly here
            # jmp label
            case "jmp":
                expect = 1
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    # check that the argument is an integer 
                    try:
                        arg = int(args[0])
                    except:
                        print(f"error: {args[0]} is not an integer.")
                        return 1 
                    # if we're here, we have arg of type int
                    if arg < 0 or arg > len(self.program_memory) - 1:
                        # if arg is less than zero or greater than the number
                        # of instructions in program memory, reject
                        print(f"error: no instruction at {arg}")
                        return 1
                    else:
                        # arg is an integer in the proper range
                        # update value of program counter to go to the desired
                        # label (basically line number)
                        print(f"DEBUG: {self.pc}: jumping to label {arg}")
                        self.pc = arg
                        return 0

            # branch if equal
            # beq reg_1, reg_2, label
            # sets program counter to the label if contents of registers are equal
            # otherwise, increment program counter by 1
            case "beq":
                expect = 3
                if len(args) != expect:
                    print(f"error: {self.pc}: wrong number of args (expected {expect}; got {len(args)})")
                    return 1
                else:
                    label = args[2]
                    print(f"DEBUG: {self.pc}: label {label} given")
                    # need one additional check here to ensure 
                    # that the label makes sense
                    try:
                        label = int(label)
                        print(f"DEBUG: {self.pc}: label {label} is an integer (good)")
                    except:
                        print(f"error: {self.pc}: input {label} is not an integer")
                        return 1

                    # now label is cast as int
                    if label < 0 or label > len(self.program_memory) - 1:
                        print(f"error: {self.pc}: label {label} is out of program memory range")
                        # this is a fail state as well; don't increment program counter
                        return 1

                    # now label is of the correct type and in correct range
                    print(f"DEBUG: {self.pc}: sending args {args[0]}, {args[1]}, {args[2]}")
                    # send the instruction to the execution core and await its reply
                    status = self.core.beq(args[0], args[1], args[2])
                    print(f"DEBUG: received status {status} from core")
                    if status == 0:
                        # register contents equal;
                        # jump the program counter to the specified label
                        self.pc = label
                        return 0
                    elif status == 2:
                        # register contents NOT equal;
                        # do not brach; increment program counter 
                        self.pc += 1 
                        return 0


















'''
DEBUG MACHINE
'''
testcore = Machine(8)
tc = Controller(testcore)

# load the test program into the debug machine
tc.load_program("./fib")


'''
for i in range(0, len(tc.program_memory)*8):
    # execute the instruction in program memory under the label
    # indicated by the program counter
    tc.execute(tc.program_memory[tc.pc])
'''
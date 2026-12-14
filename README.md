# Word RAM Emulator

An object-oriented Python emulator for the $`w`$ -bit Word RAM model of computation. This design implements a Harvard architecture, separating memory into separate sections for instructions and data.

The machine $W$ is defined as a 5-tuple $$W = \langle M, R, PM, PC, w \rangle, $$ where

$M$: (Random Access) Memory. $2^w$ addresses each containing a $w$-bit integer. 

$R$: Registers. By default, 16 addresses each containing a $w$-bit integer.

$PM$: Program memory. Contains a list of instructions executable by the machine (see Instruction Set).

$PC$: The program counter; a nonnegative integer.

$w$: The word size (Default $w=8$).

This model is implemented in Python for ease of comprehension and modification for verification, program synthesis, and fine-grained complexity purposes. It is not designed purely for performance.

# Requirements and Dependencies
Python: Python 3.10 or newer is required due to use of match/case statements.

External dependencies: None (pure Python).

# Quick Start
It is easiest to run the machine in Python's interactive mode.

```bash
git clone https://github.com/mmrobin/word-ram
cd word-ram
python3 -i machine.py
```
Once inside the interactive Python session:
```python
my_mem_alu = MemALU(8) # let word size w = 8
my_controller = Control(my_mem_alu)
my_controller.load_program("./my_wram_program.wram")
my_controller.run()
```
It is important to initialize the MemALU component first and the Control component second with the initial MemALU inside it, as above. If the Control component is named `my_controller`, then the MemALU can be accessed as `my_controller.core`.

To inspect each of the elements of the machine, use:
```python
my_controller.core.registers
my_controller.core.memory
my_controller.pc
my_controller.program_memory
```
To execute the instruction in program memory under the program counter:
```python
my_controller.step()
```
To run the entire program:
```python
my_controller.run()
```

# Instruction Set
The machine $W$ has a 3-operand ISA, where all instructions are defined to be $O(1)$. The machine will automatically halt on any unknown or badly formatted instruction, out-of-range error, or type mismatch. This prevents $W$ from crashing the Python environment.

All arguments are unsigned integers. Let `rx` refer to register $x$ and `my` refer to memory address $y$. Let $k$ refer to any unsigned, machine-sized integer $k \in [0, 2^w)$.

Data movement:
```
load r1 m1     // load the contents of memory address m1 into register r1.
loadi r1 k     // load the unsigned integer k into register r1.
store r1 r2    // store the contents of register r2 in the memory address at r1.
```
Arithmetic operations (all mod $2^w-1$ by definition):
```
add r1 r2 r3   // add the contents of registers r2 and r3 and store the result in register r1.
sub r1 r2 r3   // subtract the contents of r3 from r2 and store the result in register r1.
mul r1 r2 r3   // multiply the contents of registers r2 and r3 and store the result in register r1.
div r1 r2 r3   // floor divide contents of register r2 by r3 and store the result in register r1.
```
Logic operations (treat unsigned integers as their little endian base 2 representations for bitwise comparison):
```
bsl r1 r2 r3   // bitshift the contents of register r2 LEFT by a number of places equal to the contents of r3, and store in r1.
bsr r1 r2 r3   // as above, but RIGHT instead of LEFT.
land r1 r2 r3  // take bitwise logical AND of contents of registers r2 and r3 and store the result in register r1.
lor r1 r2 r3   // take bitwise logical OR of contents of registers r2 and r3 and store the result in register r1. 
lxor r1 r2 r3  // take bitwise logical XOR of contents of registers r2 and r3 and store the result in register r1. 
lnot r1 r2     // take bitwise logical NOT of contents of register r2 and store the result in register r1.
```
Control flow:
```
beq r1 r2 k    // branch to label k if contents of registers r1 and r2 are equal, else increment program counter.
jmp k          // jump to label k.
```

# Example
We can compute the first ten Fibonacci numbers with this machine by loading and running the included `fib.wram` program. In the Python interactive shell:

```python
my_fib_ALU = MemALU(8)
my_fib_control = Control(my_fib_ALU)
my_fib_control.load_program("./fib.wram")
```
This initializes a machine and loads the Fibonacci program into its memory. To run the program:
```python
my_fib_control.run()
```
The included program computes the first 10 Fibonacci numbers and writes them to successive addresses in RAM. To see this:
```python
my_fib_control.core.memory()

[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 0, ..., 0]
```
# Status
In development.

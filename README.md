In Development

# Word RAM Emulator

An object-oriented Python emulator for the $`w`$ -bit Word RAM model of computation. This design implements a Harvard architecture, separating memory into separate sections for instructions and data.

The machine $W$ is defined as a 5-tuple $$W = \langle M, R, PM, PC, w \rangle, $$ where

$M$: (Random Access) Memory. $2^w$ addresses each containing a $w$-bit integer. 

$R$: Registers. By default, 16 addresses each containing a $w$-bit integer.

$PM$: Program memory. Contains a list of instructions executable by the machine (see Instruction Set).

$PC$: The program counter; a nonnegative integer.

$w$: The word size (Default $w=8$).

This model is implemented in Python for ease of comprehension and modification for verification, program synthesis, and fine-grained complexity purposes.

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
my_mem_alu = MemALU(8)
my_controller = Control(my_mem_alu)
my_controller.load_program("./my_wram_program")
my_controller.run()
```

It is possible to inspect the registers, RAM, 




# Instruction Set
The machine has a fairly standard 3-operand ISA, where all operations are defined to be O(1).

```



```

# Example
We can compute Fibonacci numbers on this machine using the included `fib.wram` file.
```python
[make machine]
[load into memory]
```


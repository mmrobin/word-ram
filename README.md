In Development

# Word RAM Emulator

An object-oriented Python emulator for the w-bit Word RAM model of computation. This design implements a Harvard architecture, separating memory into instructions and data.
# Quick Start
[how to get this up and running]

```bash
git clone [this]
cd [this]
python3 -i machine.py
```
Once inside the interactive Python session:
```python
[make the machine]
[load a program]
```

# Instruction Set
We use a standard 3-operand ISA, where all operations are defined to be O(1).

# Example
We can compute Fibonacci numbers on this machine using the included `fib.wram` file.
```python
[make machine]
[load into memory]
```


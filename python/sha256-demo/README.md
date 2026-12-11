
   _____ __  _____        ___   ___________
  / ___// / / /   |      |__ \ / ____/ ___/
  \__ \/ /_/ / /| |________/ //___ \/ __ \ 
 ___/ / __  / ___ /_____/ __/____/ / /_/ / 
/____/_/ /_/_/  |_|    /____/_____/\____/  
                                          




SHA-256 game state detector
===========================

A little experiment inspired by my Khet3D project, where I used
SHA-256 hashing to detect previously encountered game states.

I wanted to revisit hashing and understand what was actually
happening beyond simply calling hashlib.sha256().

What I explored
---------------

- Encoding strings into bytes using encode()
- Binary and hexadecimal representations
- The difference between digest() and hexdigest()
- Determinism, collision resistance and the avalanche effect
- Using sets to keep track of previously encountered states
- Writing tests using assert
- Benchmarking execution time and memory usage

I initially used a global set to store visited states but later
refactored the function to accept a set as an argument and return
a boolean instead of printing directly. This made testing a lot
easier.

Running the program
-------------------

    make run

Running the tests (6 in total):

    make test

Running the benchmark:

    make benchmark

A little experiment with performance
------------------------------------

I wanted to see how long it would take to hash the same game
state 100,000 times on my machine (ThinkPad X390, WSL, Python 3.12).

Run 1:
- Time: 0.073922 seconds
- Hashes per second: 1,352,774

Run 2:
- Time: 0.079285 seconds
- Hashes per second: 1,261,270

The execution time varied slightly between runs.

Memory experiment
-----------------

I also used sys.getsizeof() to compare the memory occupied by
the original state and its two hash representations.

State used: "XO..X.O.."

| Representation     | Size      |
|--------------------|-----------|
| Original state     | 50 bytes  |
| Raw digest         | 65 bytes  |
| Hexadecimal digest | 105 bytes |

Interestingly, the original state occupied less memory than
either hash representation. I initially thought hashing would
automatically save memory, but that clearly depends on the
size of the original input.

The raw digest itself is 32 bytes, while its hexadecimal
representation consists of 64 characters. The measurements
above also account for Python object overhead.

For larger game states, storing fixed-length hashes could
potentially be more memory-efficient.

Of course, this is a fairly small experiment. I haven't measured
the memory occupied by the entire visited set or compared SHA-256
against other hashing algorithms.

Some additional practice
------------------------

I also used this project as an opportunity to get more comfortable
with Vim, Git, Makefiles and reading Python tracebacks.

Nothing particularly fancy here, just learning by experimenting.
 

# Computer Engineering Coursework

A curated collection of undergraduate Computer Engineering implementations from **Ankara University**, organized by technical discipline (C, Python, VHDL, Java, and Lex/Yacc).

## Repository Map

| Discipline | Directory | Language / Tools | Description |
|---|---|---|---|
| **Algorithms** | [`algorithms/`](algorithms/) | Python | Dynamic programming longest palindromic subsequence, $O(\log k)$ $k$-th smallest element in two sorted arrays, and $O(n \log n)$ merge-sort inversion counter |
| **Digital Design & Computer Architecture** | [`digital-design/alu-8bit/`](digital-design/alu-8bit/) | VHDL | 8-bit Arithmetic Logic Unit (`alu.vhd`) with 4-bit opcode, Zero/Carry/Overflow flags, and simulation testbench (`alu_tb.vhd`) |
| **Digital Design** | [`digital-design/traffic-light-fsm/`](digital-design/traffic-light-fsm/) | VHDL | 8-state North/West intersection traffic light finite state machine (`T23_TrafficLights.vhd`) |
| **Compilers (PLC)** | [`compilers/mpl-lexer-parser/`](compilers/mpl-lexer-parser/) | Flex / Bison (Lex/Yacc) | Lexical analyzer (`mpl.l`), grammar (`mpl.y`), and sample program (`myprog.mpl`) for a mini programming language (`begin`/`end`, types, `if`/`else`, `while`) |
| **Compilers (PLC)** | [`compilers/shift-reduce-parser/`](compilers/shift-reduce-parser/) | Python | Table-driven LR shift-reduce parser with ACTION/GOTO tables (`shift_reduce_parser.py`) |
| **Optimization** | [`optimization/`](optimization/) | Python (`numpy`, `matplotlib`) | Genetic Algorithm (`ga_tsp.py`) and Particle Swarm Optimization (`pso_tsp.py`) solvers for the Traveling Salesman Problem |
| **Operating Systems** | [`operating-systems/pthread-semaphore-league/`](operating-systems/pthread-semaphore-league/) | C (POSIX `pthread`, `semaphore.h`) | Multi-threaded league standings calculator synchronizing shared global min/max updates via a POSIX semaphore |
| **Computer Networks** | [`computer-networks/shannon-capacity-tcp/`](computer-networks/shannon-capacity-tcp/) | C (POSIX TCP sockets) | Client/server application computing Shannon channel capacity $C = B \log_2(1 + \text{SNR})$ and selecting the highest-capacity channel |
| **Data Structures** | [`data-structures/`](data-structures/) | C | Sorted alternating linked-list merge (`merge.h` + `test_merge.c`), doubly-linked queue max-step selector (`queue_max.c`), level-order BST with balance factors (`bst.c`), and prefix-search phonebook BST (`phonebook_bst.c`) |
| **AI Engineering** | [`ai-engineering/rag-prompt-validation/`](ai-engineering/rag-prompt-validation/) | Python | Deterministic prompt-engineering & guardrail ablation (`V0` → `V3`) measuring JSON validity, citation grounding, abstention, and prompt-injection defense |
| **Data Analysis** | [`data-analysis/credit-card-default/`](data-analysis/credit-card-default/) | Python (`pandas`, `scikit-learn`, `imblearn`) | UCI Credit Card Default cleaning, SMOTE balancing, baseline classifiers, and demographic/payment EDA scripts (COM2502 Group 9) |
| **Java / Signal Display** | [`java/phonocardiogram-viewer/`](java/phonocardiogram-viewer/) | Java Swing (`javax.sound.sampled`) | Desktop WAV waveform and BPM visualizer for heart-sound recordings (`PhonoApp.java`) |

## Quick Build & Run Examples

### C (Linux / WSL)

```bash
# Operating Systems (pthreads + semaphore)
gcc -Wall -O2 operating-systems/pthread-semaphore-league/league_stats_pthreads.c -pthread -o league_stats

# Computer Networks (TCP Shannon capacity)
gcc -Wall -O2 computer-networks/shannon-capacity-tcp/server.c -lm -o shannon_server
gcc -Wall -O2 computer-networks/shannon-capacity-tcp/client.c -o shannon_client

# Data Structures
gcc -Wall -O2 data-structures/alternating-linked-list-merge/test_merge.c -o test_merge && ./test_merge
gcc -Wall -O2 data-structures/binary-search-tree/bst.c -o bst
gcc -Wall -O2 data-structures/binary-search-tree/phonebook_bst.c -o phonebook_bst
gcc -Wall -O2 data-structures/doubly-linked-queue/queue_max.c -o queue_max

# Compilers (Flex + Bison)
cd compilers/mpl-lexer-parser
bison -d -y mpl.y && flex mpl.l && gcc lex.yy.c y.tab.c -o mpl
./mpl < myprog.mpl   # prints "Program OK"
```

### Python

```bash
# Deterministic RAG prompt-validation ablation (V0 -> V3)
python ai-engineering/rag-prompt-validation/rag_validation_experiment.py

# LR Shift-Reduce Parser
python compilers/shift-reduce-parser/shift_reduce_parser.py
```

### Java

```bash
javac -d out java/phonocardiogram-viewer/PhonoApp.java
```

## Notes

- Standalone senior/flagship projects (`python-release-verifier`, `deepfake-image-detection`, `eurosat-land-cover-classification`, `fuzzy-credit-evaluation`, `car-rental-management`, `facial-expression-recognition`) live in their own repositories on [`@dnrlburak`](https://github.com/dnrlburak).
- Automated CI compiles all C and Java sources and smoke-tests the pure-Python modules on every push.

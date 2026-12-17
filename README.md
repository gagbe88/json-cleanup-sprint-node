# json-cleanup-sprint-node

This repository holds my entry for the make.fun contest `u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`, a judged code contest where each entry is a single Node.js 22 program that reads a JSON array from stdin, keeps the first record per id, sorts the survivors by ascending numeric id, and writes the array to stdout. I kept the program small and readable: one Set for seen ids, one filter pass, one numeric sort, and no mutation of the input records. `main.py` emits that program as text to `/output/entry.txt`, falling back to `output/entry.txt`, and the emitted program stays well under the 1000 character cap.

[![make.fun contest](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![contest rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gagbe88/json-cleanup-sprint-node/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![contest reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gagbe88/json-cleanup-sprint-node/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

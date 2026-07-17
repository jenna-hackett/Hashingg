# Hash Function Implementation Report

**Author:** Jenna Hackett, 000969721
**Course:** ITSC 320 – Software Security
**Instructor:** Kokub Sultan
**Date:** July 17, 2026

---

## I. Introduction

This report documents the implementation of a simple hash function in Python, including collision analysis, collision handling via chaining, and the application of salting for secure hashing. The keys used throughout this implementation are Harry Potter character names.

---

## II. Hash Function Implementation

The hash function implemented in this activity takes a key as input, converts it to a string, calculates the sum of the ASCII values of each character, and returns the result modulo 10 — producing a hash value between 0 and 9.

When applied to the list of Harry Potter character keys, the function produced the following key-hash pairs:

| Key        | Hash Value |
| ---------- | ---------- |
| harry      | 2          |
| hermione   | 5          |
| ron        | 6          |
| dumbledore | 2          |
| voldemort  | 5          |
| snape      | 0          |
| draco      | 2          |
| luna       | 6          |
| neville    | 1          |
| sirius     | 9          |

---

## III. Collisions

A collision occurs when two or more keys produce the same hash value. In the output above, several collisions are evident:

- `harry`, `dumbledore`, and `draco` all hash to 2
- `hermione` and `voldemort` both hash to 5
- `ron` and `luna` both hash to 6

Collisions are an inherent challenge in hashing — since the hash function maps a large input space to a fixed output range (0–9 in this case), it is statistically inevitable that some keys will share the same hash value. The smaller the output range, the more frequently collisions will occur.

### Collision Handling — Chaining

To handle collisions, chaining was implemented using a linked list structure. Each index in the hash table stores a linked list of Node objects, where each node holds a key-value pair. When a collision occurs, the new node is simply appended to the end of the linked list at that index, rather than overwriting the existing entry. When searching for a key, the linked list at the relevant index is traversed until the matching key is found.

---

## IV. Salting

### What is Salting?

Salting is the practice of appending or prepending a random value — called a salt — to a key before hashing it. The salt is unique for each key and is generated randomly at the time of hashing.

### Why is Salting Important?

Without salting, identical keys always produce identical hash values. This makes hashed data vulnerable to rainbow table attacks, where an attacker precomputes a large table of hash values for common inputs and uses it to reverse-engineer the original key from its hash. Since passwords are often common words or simple strings, this is a realistic and dangerous threat.

By adding a unique, random salt to each key before hashing, even identical keys will produce completely different hash values. This means an attacker cannot use a precomputed rainbow table — they would need to recompute the hash for every possible input combined with every possible salt, which is computationally infeasible.

In this implementation, `os.urandom(16)` was used to generate a cryptographically secure random salt for each key. The salted hash function concatenates the salt with the key, sums the ASCII values of the combined string, and returns an 8-character hexadecimal string. As demonstrated in the script, the same key — `harry` — produces a completely different hash value each time it is hashed with a different salt, confirming that salting effectively prevents rainbow table attacks.

---

## V. Observations and Findings

- The simple hash function is easy to implement but produces frequent collisions due to its small output range (0–9).
- Chaining is an effective and straightforward method for handling collisions without discarding any data.
- Salting is a critical security measure — without it, hashed values are vulnerable to precomputed attacks. With it, each hash is effectively unique even for identical inputs.
- The use of `os.urandom()` ensures that salts are cryptographically secure and unpredictable, making the salted hash function significantly more resistant to attack.

---

## VI. References

[1] K. Sultan, "Module 4: Cryptography," ITSC 320 – Software Security, Southern Alberta Institute of Technology, 2026.

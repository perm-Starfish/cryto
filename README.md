# Crypto Homework 3 – Programming Problems 3.1 and 3.4

## Environment
- Python **3.10+**
- requires wordfreq

### 3.1 Caesar cipher

### Features
* Encrypt and decrypt with any shift k
* Preserves uppercase/lowercase letters
* Leaves non-letters unchanged

### Usage

Encrypt:
```bash
python caesar_cipher.py encrypt -k 3 -t "Hello World"
```

Decrypt:
```bash
python caesar_cipher.py decrypt -k 3 -t "Khoor Zruog"
```

Use a file as input:
```bash
python caesar_cipher.py encrypt -k 5 -i input.txt -o output.txt
```

### 3.4 Monoalphabetic Cipher Attack

This program performs an automated attack on a monoalphabetic substitution cipher using frequency analysis and heuristic search.

### Methods

* **Word-level scoring**
  Uses the `wordfreq` library to evaluate how likely words are in English.

* **Character-level scoring**
  Uses common English bigram patterns to evaluate letter sequence likelihood.

* **Search algorithm**
  Hill climbing with random restarts is used to optimize the substitution key.

### Features

* No manual intervention required
* Outputs top 10 candidate plaintexts
* Does not rely on external training text or datasets

### Installation

```bash
pip install wordfreq
```

### Usage

```bash
python mono_sub_attack.py
```

Then input ciphertext.


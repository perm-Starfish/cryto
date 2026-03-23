from __future__ import annotations

import argparse
from pathlib import Path

ALPHABET_SIZE = 26


def shift_char(ch: str, key: int) -> str:
    if not ch.isalpha():
        return ch
    base = ord('A') if ch.isupper() else ord('a')
    offset = ord(ch) - base
    return chr((offset + key) % ALPHABET_SIZE + base)


def encrypt(plaintext: str, key: int) -> str:
    key %= ALPHABET_SIZE
    return ''.join(shift_char(ch, key) for ch in plaintext)


def decrypt(ciphertext: str, key: int) -> str:
    key %= ALPHABET_SIZE
    return ''.join(shift_char(ch, -key) for ch in ciphertext)


def brute_force(ciphertext: str) -> list[tuple[int, str]]:
    return [(k, decrypt(ciphertext, k)) for k in range(ALPHABET_SIZE)]


def read_text(text: str | None, infile: str | None) -> str:
    if text is not None:
        return text
    if infile is not None:
        return Path(infile).read_text(encoding='utf-8')
    raise ValueError('Please provide either --text or --infile.')


def main() -> None:
    parser = argparse.ArgumentParser(description='General Caesar cipher')
    subparsers = parser.add_subparsers(dest='command', required=True)

    def add_common_arguments(p: argparse.ArgumentParser, with_key: bool = True) -> None:
        if with_key:
            p.add_argument('-k', '--key', type=int, required=True, help='Shift key (integer)')
        p.add_argument('-t', '--text', type=str, help='Input text')
        p.add_argument('-i', '--infile', type=str, help='Read input text from file')
        p.add_argument('-o', '--outfile', type=str, help='Write result to file')

    p_enc = subparsers.add_parser('encrypt', help='Encrypt plaintext')
    add_common_arguments(p_enc, with_key=True)

    p_dec = subparsers.add_parser('decrypt', help='Decrypt ciphertext')
    add_common_arguments(p_dec, with_key=True)

    p_brute = subparsers.add_parser('brute', help='Try all 26 Caesar shifts')
    add_common_arguments(p_brute, with_key=False)

    args = parser.parse_args()
    data = read_text(args.text, args.infile)

    if args.command == 'encrypt':
        result = encrypt(data, args.key)
    elif args.command == 'decrypt':
        result = decrypt(data, args.key)
    else:
        lines = [f'key={k:2d}: {text}' for k, text in brute_force(data)]
        result = '\n'.join(lines)

    if args.outfile:
        Path(args.outfile).write_text(result, encoding='utf-8')
    else:
        print(result)


if __name__ == '__main__':
    main()

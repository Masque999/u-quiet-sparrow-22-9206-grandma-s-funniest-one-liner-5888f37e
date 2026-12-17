# Grandma's Funniest One-Liner

A tiny deterministic program that writes one funny text message in
Grandma's voice to `entry.txt` in the output directory.

The line plays on the modern phone setting every grandkid knows:
Grandma has her own low-tech version of Do Not Disturb, and it
involves her teeth going in and her hearing aid coming out.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

The program validates that the line is a single line of at most
120 characters before writing it, creates the output directory if
needed, and reads the file back to confirm it matches exactly.
Running it twice produces byte-identical output.

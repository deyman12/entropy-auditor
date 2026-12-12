# Entropy Auditor

Feed it a sample from a random generator and get monobit, chi-square, runs, Shannon, and min-entropy statistics with a plain verdict.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/entropy-auditor.git
```

## Usage

```bash
head -c 100000 /dev/urandom > sample.bin
entropy-auditor sample.bin
```

## Notes

- Statistics can convict a bad generator, never acquit one: a counter encrypted with a fixed key passes every test here and is still predictable. Passing means 'no evidence of bias in this sample'.

## License

MIT

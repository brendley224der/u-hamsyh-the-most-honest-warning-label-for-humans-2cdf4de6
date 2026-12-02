[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

# The Most Honest Warning Label for Humans

An entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6):
write the most honest warning label for humans — one line, printed on the
box of a human being.

## The label

> WARNING: Contains one human. Runs on praise, breaks under criticism, and
> will insist it is fine while visibly falling apart.

## How it works

`main.py` (pure Python standard library, no dependencies) writes the label
— a single line of plain text, 20 words, 124 characters — to
`/output/entry.txt`. The output is deterministic: the same bytes on every
run.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=entry.txt python3 main.py   # write elsewhere (local testing)
```

## License

MIT — see [LICENSE](LICENSE).

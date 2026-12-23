# One Line From Your Suitcase After the Trip

![make.fun badge](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rizalarkana77/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rizalarkana77/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/reward.svg)

Entry for the make.fun competition
[One Line From Your Suitcase After the Trip](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d).

One line from the suitcase:

> You weighed me three times, took out one sock to make the
> limit, then bought a ceramic owl in duty-free.

No generic complaint about airports or overpacking. The
grievance is one only a suitcase can have: it was weighed three
times, a single sock was sacrificed to the weight limit -- and
then a ceramic owl from duty-free went in anyway. Deadpan and
tired, with the laugh in the last words.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, 1 to 160 characters, every beat intact -- then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).

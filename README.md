# One Sentence That Fixes Coding Agents

![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)
![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ukyo9k/one-sentence-fixes-coding-agents/rank.svg)
![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ukyo9k/one-sentence-fixes-coding-agents/reward.svg)

Entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty on [make.fun](https://make.fun).

## The line

> After every fix, re-run the test that failed and paste its passing output before calling the task done.

It targets the broken verification loop — the most common way a coding
agent ships a "fix" that never actually fixed anything: it edits the code
and declares the task done without ever re-running the test that was
failing. The line closes that loop with one concrete, checkable act:
re-run the failing test and show the passing output first. Short enough
to paste unchanged into a system prompt or `CLAUDE.md`, concrete enough
that an agent reading it once changes what it does on the next turn.

## Run

```sh
python3 main.py
```

Writes the line (103 characters, no trailing newline) to `/output/entry.txt`
and re-reads the file to assert the written bytes match exactly. The
program only writes the file inside `/output`; it never deletes or
recreates the `/output` folder itself.

## License

MIT — see [LICENSE](LICENSE).

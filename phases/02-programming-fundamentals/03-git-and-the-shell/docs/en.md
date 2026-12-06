# Git and the Shell

> See why git can notice any change to history, and chain small shell tools with pipes.

**Type:** Build   **Prerequisites:** none   **Time:** ~15 minutes

![Cover illustration for Git and the Shell](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

Git works like a notebook where every page is stamped with a fingerprint of its contents and of the page before it. Change an old page secretly and its fingerprint changes, so the next page no longer matches, and the mismatch runs to the end.

The shell lets you chain small tools in the same spirit. Each one prints text, and the next one reads that text.

## Key Terms

- **Commit**: a saved snapshot of your files, plus a pointer to the commit before it.
- **Hash**: a fixed-length fingerprint computed from content. Any change to the content gives a different one.
- **Branch**: a movable label that points to one commit.
- **Shell**: the program where you type commands, such as bash.
- **Pipe**: a link that sends one command's output to the next command as its input.

## The Problem

A model trained last month gave better results than today's, and nobody remembers what changed. How can a project keep every version and prove none was altered?

## The Concept

AI work changes code, data and settings constantly, so you need a history that cannot be quietly rewritten.

[![Commit ids all changing after the first commit is edited](../assets/clip.gif)](../assets/clip.mp4)

*Four commits each hold their parent's id. Editing the first message changes all four ids.*

![Where a change travels in git](../assets/diagram-git-places.gif)

*You edit, stage with add, and seal with commit.*

![Three shell tools joined by pipes](../assets/diagram-shell-pipe.gif)

*Each tool reads the previous one's text.*

![Hash bits changed by editing one character](../assets/fig-hash-bits.gif)

*Editing one character flips about half of the 160 hash bits.*

<details><summary>The math (optional)</summary>

A file's id is the SHA-1 of the text `blob <size>`, a zero byte, and the file. For `hello` plus a newline that is `ce013625030ba8dba906f756967f9e9ca394464a`, which `git hash-object` also prints. SHA-1 has 160 bits, and a good hash flips about half of them, around 80, when one character changes.

A commit's id covers its files and its parent's id. Editing commit 1 of 4 therefore changes all 4 ids, while editing only the last changes 1.

</details>

## Build It

A commit hashes its file ids, the parent id and the message. The same file in two commits is stored once, because its id is the same.

```python
def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
```

`Repo.commit`, `log`, `checkout` and `diff` build on it, and `uniq_count` does what `sort | uniq -c` does. Our commit text is simplified, so only the file ids match git.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/02-programming-fundamentals/03-git-and-the-shell -q
python3 phases/02-programming-fundamentals/03-git-and-the-shell/code/main.py
```

## Use It

Real git does the same with `git log`, `git diff` and `git checkout`. In a shell, try `grep ERROR run.log | sort | uniq -c`.

Sources: [Pro Git](https://git-scm.com/book/en/v2),
[The Linux Command Line](https://linuxcommand.org/tlcl.php).

## Ship It

`outputs/skill-safe-git-workflow.md` checks a change before it is committed and finds the commit that broke something.

## Exercises

1. Run `blob_id(b"hello")` and compare it with `printf hello | git hash-object --stdin`.
2. Change only the last commit message in `replay` and count how many ids change.
3. Write the pipeline that lists the three most common lines in a log.

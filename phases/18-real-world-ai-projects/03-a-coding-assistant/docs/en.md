# A Coding Assistant

> Build a fix loop that edits only a copy of a task folder, runs one fixed test command, and stops when the tests pass.

**Type:** Build   **Prerequisites:** 18/02 A Knowledge Assistant   **Time:** ~15 minutes

![Cover illustration for A Coding Assistant](../assets/cover.jpg)

*AI-generated illustration (Z-Image Turbo)*

## In Plain Words

A coding assistant is a helper you lock in a small room with one broken program. It may change the program, and the only thing it may do is press a test button. If the lights go green it stops. If not, it tries again, up to three times. It cannot open the door to the rest of the house, and it cannot choose a different button.

## Key Terms

- **Tool**: a function the app lets the model call, such as reading or writing a file.
- **Sandbox**: a folder copy the model may touch, with every other path refused.
- **Test command**: the one fixed command that checks the code, chosen by the app.
- **Timeout**: a time limit after which a running command is stopped.
- **pass@k**: the share of tasks solved within k attempts.

## The Problem

Six small functions each have a bug and one test. How do you let a model fix them without letting it touch your other files, run anything it likes, or loop forever?

## The Concept

The model only proposes text. Your code decides where it can write, what runs and when to stop.

[![Attempt cells open one by one, failures orange and passes blue](../assets/clip.gif)](../assets/clip.mp4)

*Each row is one bug. Each cell is one attempt, and a row stops at its first pass.*

![The fix loop with at most three attempts](../assets/diagram-fix-loop.gif)

*The model never picks the command.*

![Every path is resolved and checked first](../assets/diagram-path-check.gif)

*Tools are the only door to your files.*

![Attempts used per task](../assets/fig-attempts-per-task.gif)

*Three tasks pass on the first try. Five pass within three. `median` never does.*

<details><summary>The math (optional)</summary>

Six tasks, three attempts each. Passing attempts are: add 1, first_word 1, vowels 1, is_even 2, clamp 3, median none. So pass@1 is 3 of 6, which is 0.50. Pass@3 is 5 of 6, which is 0.83.

The stand-in model replays scripted patches, so these numbers are fixed. With a real model they vary from run to run, so run each task several times.

</details>

## Build It

Resolve every path, refuse any that leaves the folder, and run tests with a fixed command and a timeout.

```python
def path(self, rel):
    p = (self.root / rel).resolve()
    if not p.is_relative_to(self.root):
        raise PermissionError(f"path leaves the task folder: {rel}")
    return p

def run_tests(root, timeout=30):
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-x", "-q"],
                       cwd=root, capture_output=True, text=True, timeout=timeout)
    return p.returncode == 0
```

The `-B` flag matters. Two patches of equal size written within one second can reuse a cached `.pyc` and run the old code.

```bash
cd ai-engineering-roadmap-guide
python3 -m pytest phases/18-real-world-ai-projects/03-a-coding-assistant -q
python3 phases/18-real-world-ai-projects/03-a-coding-assistant/code/main.py
```

## Use It

Real assistants add tools such as search and run, and a real model chooses the patch. Keep the same three limits: a folder copy, a fixed test command and an attempt cap.

Sources: [Claude tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview),
[Python pathlib](https://docs.python.org/3/library/pathlib.html),
[SWE-bench](https://arxiv.org/abs/2310.06770).

## Ship It

`outputs/skill-coding-assistant-check.md` reviews a coding loop for its sandbox, fixed command, timeout and attempt cap.

## Exercises

1. Add a seventh bug with its test and a patch that fixes it on the second try.
2. Make the model try to write `../evil.txt` and check that the loop survives.
3. Lower the timeout to 1 second and add a patch that hangs.

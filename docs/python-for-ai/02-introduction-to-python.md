# Chapter 2 — Introduction to Python

## Learning objectives

By the end of this chapter, you should be able to:

- Describe Python as a programming language and name its creator.
- Explain, at a high level, how people use Python.
- Identify a few strengths and limits of the language.
- Read a tiny Python example and describe its visible result.
- Explain why Python itself is not an AI model.

## Prerequisites

Read [Chapter 1 — Introduction to Programming](01-introduction-to-programming.md) first. You need no prior coding experience. This chapter's short code sample is a preview; Chapter 4 will guide you through writing and running a first program.

## 1. What is Python?

Python is a **programming language**: it has agreed words and rules that let people write instructions for a computer. The language gives people a readable way to describe tasks. The Python interpreter, introduced more fully in Chapter 5, runs those instructions. The [Python FAQ](https://docs.python.org/3.12/faq/general.html) describes Python as a general-purpose language with clear syntax and support for different kinds of work.

Python began in the early 1990s as a project by Guido van Rossum in the Netherlands. Its name came from the comedy group Monty Python, not from the snake. Python has grown through work by many people and is maintained as a community project. See the official [Python history](https://docs.python.org/3/license.html#history-of-the-software) for the history.

## 2. A first look at Python

This small line asks Python to display a message:

```python
print("A plan can become a program.")
```

### Line-by-line explanation

- `print` is a built-in Python instruction for displaying information.
- The parentheses `(...)` hold the information to display.
- The quotation marks show that the words inside are text.
- The period at the end is ordinary text because it is inside the quotation marks.

If this line is run, the expected output is:

```text
A plan can become a program.
```

The line uses Python's written rules, or **syntax**. A human can often understand the intended message even if punctuation is missing; Python expects the syntax to be correct. Chapter 4 explains each part while you write and run a first program.

## 3. What Python is used for

Python is used in many areas, including:

- small personal scripts that automate repeated tasks;
- websites and services that respond to requests;
- data analysis and scientific work;
- machine learning and AI applications;
- teaching programming concepts.

Python is useful in these areas because it has a large collection of built-in features and optional libraries created by its community. A **library** is reusable code that someone can use instead of writing every tool from scratch. Libraries are not needed for the first lessons.

## 4. Strengths and limits

### Strengths

- Python's syntax is designed to be readable compared with many programming languages.
- It runs on macOS, Windows and Linux.
- A broad set of libraries supports many kinds of work.
- New learners can start with small programs and add ideas gradually.

### Limits

- Python may run slower than some compiled languages for certain tasks. The right tool depends on the work being done.
- A large library ecosystem means a project must choose and manage its dependencies carefully.
- Readable syntax does not make a program correct by itself. People still need to plan, test and explain their programs.
- AI libraries do not remove the need to understand data, assumptions and errors.

These are general trade-offs, not a promise that Python is best for every task.

## 5. Python and AI

Python is often used to prepare data, run machine-learning tools and connect parts of an AI application. Python is the language used to give instructions. An AI model is a separate program component that has been trained or otherwise built to produce outputs from inputs. A Python `print` instruction, or a Python `if` rule, does not become AI simply because it is written in Python.

## Common mistakes and corrections

- **Mistake: Python and the interpreter are the same thing.** Python is the language; a Python interpreter is software that runs Python instructions.
- **Mistake: Python automatically makes a program intelligent.** It does not. The program does what its instructions and connected components tell it to do.
- **Mistake: thinking the short sample is the whole language.** It demonstrates one small capability. Each later chapter adds another idea.
- **Mistake: confusing a library with Python itself.** A library is extra reusable code. Python's standard library comes with Python; other packages may need separate installation.

## Guided exercise

Read the sample again and explain what each visible part contributes. Without changing it, predict whether its output contains the quotation marks around the sentence.

**Hint:** The quotation marks tell Python where the text begins and ends. They are not part of the text value.

## Independent exercise

In two or three sentences, describe one repeated task where a small Python program could help. State the instruction the program might carry out and one limitation or check that a person should keep in mind.

**Hint:** Choose an ordinary task, such as organizing a list. Do not claim that the task requires AI.

## Knowledge check

1. Is Python a programming language, an editor, or both?
2. Name one area where Python is used.
3. Give one strength and one limit of Python.
4. Does writing a program in Python mean that it uses a trained AI model?

## Worked answers

### Guided exercise answer

`print` asks Python to display the text inside the parentheses. The quotation marks mark the text in the source code but are not displayed. The output is `A plan can become a program.` without quotation marks.

### Independent exercise example

A small Python program could alphabetize a list of book titles. I would still check that the titles were entered correctly, because the program cannot fix a misspelled title by sorting it.

### Knowledge check answers

1. Python is a programming language. An editor is a separate app for writing source code.
2. Examples include automation, websites, data analysis, science, education, or AI applications.
3. One strength is readable syntax; one limit is that it may be slower than some alternatives for certain tasks.
4. No. Python can run AI software, but a Python program can also follow ordinary instructions and rules without a trained model.

## Summary

Python is a readable, widely used programming language with strengths and trade-offs. It can be used in AI work, but it is not itself an AI model. We will learn the language in small steps, starting with setup and a first program.

## Official references

- [Python history](https://docs.python.org/3/license.html#history-of-the-software)
- [About Python](https://www.python.org/about/)
- [Python FAQ: general information](https://docs.python.org/3.12/faq/general.html)
- [Python 3.12 tutorial](https://docs.python.org/3.12/tutorial/index.html)

---

[← Chapter 1 — Introduction to Programming](01-introduction-to-programming.md) · [Next: Chapter 3 — Installing and Setting Up Python →](03-installing-and-setting-up-python.md)

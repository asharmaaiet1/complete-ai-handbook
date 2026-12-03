# Chapter 1 — Introduction to Programming

## Learning objectives

By the end of this chapter, you should be able to:

- Explain what a computer program and an instruction are.
- Describe an algorithm as an ordered plan for solving a problem.
- Tell the difference between a plan and source code.
- Trace a short set of instructions and predict its result.
- Name a few places where programs help people.

## Prerequisites

No programming or Python experience is needed. You only need to be able to read a short list of steps. The [Python setup and orientation page](01-first-steps-with-python.md) is helpful, but this chapter can be read on its own.

## 1. What is programming?

A computer can do many tasks quickly, but it needs instructions that are specific enough to follow. **Programming** is the work of planning and writing those instructions. A **program** is a set of instructions that a computer can carry out.

An instruction should say what action to take. “Put the blue card in the box” is clearer than “sort things.” Computers do exactly what their instructions say. They do not fill in missing details the way a person often can.

### Important words

- **Instruction:** one direction for a computer to follow.
- **Program:** a group of instructions that work together to do a task.
- **Problem:** the task or need we want to address.
- **Algorithm:** an ordered plan that describes how to solve a problem. It can be written in everyday language before any programming language is chosen.
- **Programming language:** a structured language used to write instructions that a computer can run. Python is one example; more languages are introduced in Chapter 2.
- **Source code:** the written instructions in a programming language, saved so people can read and change them.
- **Output:** a result a program produces, such as text shown on screen or a file it creates.

An algorithm is the plan. Source code is one way to write that plan for a computer. A plan can be discussed or checked before it becomes code.

## 2. Work through an algorithm

Imagine a library helper needs to prepare one book for a return shelf. Here is an everyday-language algorithm:

1. Pick up the returned book.
2. Read the shelf label on the book.
3. Find the shelf with the same label.
4. Place the book on that shelf.
5. Say, “Book returned.”

### Walkthrough

Follow one step at a time:

1. The helper has the book.
2. Suppose its label says `History`.
3. The helper looks for the `History` shelf.
4. The book is placed there.
5. The helper says `Book returned.`

The result of following the plan is a book on its matching shelf and a spoken message. In a computer program, that spoken message might instead be text on a screen. This example is an algorithm, not Python code; no Python has been run.

### Why order matters

If the helper tries to place the book before reading its label, the correct shelf is unknown. Algorithms put steps in an order that gives each step the information it needs. A good plan should also say what to do when an expected detail is missing. For now, we use a simple case where the label can be read.

## 3. From a problem to a program

Programmers often move through these questions:

1. **What needs to happen?** State the problem in plain words.
2. **What steps would solve it?** Write an algorithm and check its order.
3. **How will the computer receive the steps?** Write source code in a programming language.
4. **What should happen when the instructions run?** Predict the output.
5. **Did the result match the plan?** Try an example and correct unclear or wrong instructions.

This is a useful habit even for a short program. Writing code before understanding the task can produce a program that runs but solves the wrong problem.

## 4. Where programs are used

Programs help people repeat tasks, handle large amounts of information, and communicate with devices. A weather app can display a forecast. A shop can record an order. A data program can count or summarize measurements. AI software is also made of programs, but a program can be useful without AI. Later lessons will show how ordinary Python code can prepare data used by AI systems.

## Common mistakes and corrections

- **Mistake: treating an algorithm as code.** An algorithm is the plan. It can be written in plain language; source code uses the rules of a programming language.
- **Mistake: leaving a step vague.** “Put it away” does not tell a computer where or how. Name the object and action more precisely.
- **Mistake: assuming the computer will guess.** If a needed step or detail is missing, add it to the plan.
- **Mistake: changing the order without checking.** Trace each step in sequence and ask what information is available at that point.
- **Mistake: believing every program is AI.** A fixed list of instructions is a program. AI is a later subject involving methods that learn patterns from data; it is not a synonym for all software.

## Guided exercise

Write an everyday-language algorithm for putting a paper letter into an addressed envelope and preparing it to mail. Keep it to five to eight ordered steps. Include the output: what should be ready at the end?

**Hint:** Think about what must be checked before the letter is sealed. Give every step one clear action.

## Independent exercise

Write an algorithm for a classroom helper who needs to place a named worksheet in the correct student's tray. Then trace your plan for a worksheet labeled `Mina`.

**Hint:** Your steps need to use the name on the worksheet to choose a tray. What result should the helper be able to observe?

## Knowledge check

1. In your own words, what is an instruction?
2. Which comes first when planning a program: the algorithm or the source code? Why?
3. If a program follows every instruction but produces the wrong result, what should you inspect first?
4. Is a fixed rule-based program automatically an AI model?

## Worked answers

### Guided exercise example

One possible plan is:

1. Take one letter and one envelope.
2. Check that the envelope address is readable.
3. Fold the letter so it fits inside the envelope.
4. Put the letter in the envelope.
5. Seal the envelope.
6. Set the addressed envelope aside for mailing.

The expected result is a sealed envelope containing the letter and showing a readable mailing address. Another order may work if the address is checked before sealing.

### Independent exercise example

1. Pick up the worksheet.
2. Read the student's name at the top.
3. Find the tray with that same name.
4. Put the worksheet in the tray.
5. Check that the worksheet is in the matching tray.

For a worksheet labeled `Mina`, the expected result is that it is in Mina's tray. A different clear algorithm can also be correct.

### Knowledge check answers

1. An instruction is one specific direction to follow.
2. The algorithm is the plan, so it is usually written and checked before translating it into source code.
3. Inspect the plan and the actual order of the instructions. They may be incomplete, too vague, or solving a different problem.
4. No. A fixed rule-based program follows instructions written by a person. An AI model learns patterns from data.

## Summary

Programming means planning and writing instructions a computer can follow. An algorithm describes the steps; source code expresses those steps in a programming language. Clear steps and a predicted output make it easier to check whether a program solves the intended problem.

## Official references

- [Python general information and tutorial links](https://docs.python.org/3.12/faq/general.html)
- [Python introduction](https://www.python.org/about/)

---

[← Setup and orientation](01-first-steps-with-python.md) · [Next: Chapter 2 — Introduction to Python →](02-introduction-to-python.md)

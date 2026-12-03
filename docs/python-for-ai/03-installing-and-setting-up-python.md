# Chapter 3 — Installing and Setting Up Python

## Learning objectives

By the end of this chapter, you should be able to:

- Explain what a Python version number means and check the installed version.
- Install Python 3.12 or find out whether it is already available.
- Explain what the terminal and `PATH` are.
- Open a project folder in an editor and select a Python interpreter in VS Code.
- Run a script from the terminal and recognize its output.

## Prerequisites

Read Chapters 1 and 2. You do not need programming experience. This chapter assumes you can follow instructions for your computer. If you are using a school or work computer, ask its administrator before installing software.

## 1. Python versions

A version number such as `3.12.10` has three parts: `3` is the major version, `12` is the minor version, and `10` is the patch version. A **version** identifies a particular release of software. Projects may ask for a particular version so learners use compatible features and tools.

This handbook currently targets Python 3.12. The 3.12.10 release page includes the macOS and Windows installers for that version. Later 3.12 security releases may be source-only, so use an installer from the official release page or your operating system's official package source. Do not download installers from unfamiliar websites. Check the [Python release page](https://www.python.org/downloads/release/python-31210/) for the official downloads.

## 2. Install or locate Python

The **terminal** (also called a command prompt or shell) is an app where you type commands. It prints text results and messages. Open a fresh terminal after installation so it can see the newly installed Python.

### macOS

1. Download the macOS installer from the official [Python 3.12.10 release page](https://www.python.org/downloads/release/python-31210/). Choose the macOS universal2 installer if it is offered for your Mac.
2. Open the downloaded installer and follow its steps.
3. Open the Terminal app from Applications → Utilities.
4. Check the version:

   ```bash
   python3.12 --version
   ```

Expected output begins with `Python 3.12`, for example `Python 3.12.10`.

### Windows

1. Download the Windows installer from the official [Python 3.12.10 release page](https://www.python.org/downloads/release/python-31210/). For most current Windows computers, choose the 64-bit installer.
2. Start the installer. If it offers **Add python.exe to PATH**, select it. Keep the Python launcher option enabled if shown, then finish installation.
3. Open a new PowerShell window from the Start menu.
4. Check the installed 3.12 version with:

   ```powershell
   py -3.12 --version
   ```

Expected output begins with `Python 3.12`, for example `Python 3.12.10`. The `py` launcher helps choose a specific installed version. If you use the Microsoft Store, choose the Python Software Foundation's free Python 3.12 app and check the Python command aliases in Windows settings if the command does not start the expected version.

### Linux

Python is included with many Linux distributions. First open your distribution's terminal and check:

```bash
python3 --version
```

If it reports Python 3.12, you can use the `python3` command in this chapter. If Python is missing, install it using your distribution's official package manager and instructions. On Ubuntu releases that provide these Python 3.12 package names, run:

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

The first command refreshes Ubuntu's list of available packages. The second installs Python 3.12 and its support for creating separate environments. Fedora package names and commands may differ; use Fedora's official package instructions and check that they install Python 3.12. Then check the version again. If the command does not report 3.12 or your distribution does not provide these package names, use its official guidance to install Python 3.12; do not replace or remove the system Python.

### What is PATH?

`PATH` is a list of folders that your operating system searches when you type a command such as `python3.12`. If Python is installed but the terminal says the command cannot be found, the terminal may not know which folder contains Python. On Windows, the installer can add Python to `PATH`; on macOS and Linux, the installer or package manager normally sets up a usable command. Start a new terminal after installation. Avoid editing `PATH` by hand until you understand which Python installation you want to use.

## 3. Choose an editor

A **text editor** lets you write and save plain text. Do not use a word processor that inserts layout formatting into code. You can use VS Code or another plain-text editor.

To use VS Code:

1. Download and install VS Code from the official [Visual Studio Code site](https://code.visualstudio.com/).
2. Open VS Code and install the **Python** extension published by Microsoft from the Extensions view.
3. Choose **File → Open Folder** and open your handbook folder. A project folder is a place that keeps related files together.
4. Open the Command Palette (**View → Command Palette**) and choose **Python: Select Interpreter**. Select the Python 3.12 interpreter you installed. The extension helps VS Code work with Python; it does not install Python itself.
5. Open **Terminal → New Terminal**. The terminal should start in the folder you opened.

VS Code names may vary slightly between versions. See the official [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial) if a menu has moved.

## 4. Run a script

A **script** is a saved set of program instructions. A Python script usually has a name ending in `.py`. This chapter uses the example `hello.py` in the folder opened in your terminal.

To see whether the terminal is in the folder you expect, list its files:

```text
ls
```

On Windows PowerShell, `dir` also lists files. You should see `hello.py` after you create it. The command to run it depends on your operating system:

### macOS

```bash
python3.12 hello.py
```

### Windows PowerShell

```powershell
py -3.12 hello.py
```

### Linux

If `python3 --version` showed 3.12:

```bash
python3 hello.py
```

If you installed `python3.12` but `python3` starts a different version, use `python3.12 hello.py` instead. On Windows, if `py` is not available but `python --version` shows Python 3.12, use `python hello.py`.

The command names the Python program to start, followed by the script to run. Output appears below the command in the terminal. Chapter 4 creates this file and explains its Python instruction. VS Code can also run the open file with **Run Python File**; it uses the interpreter selected in the previous section.

## Common mistakes and corrections

- **The command is not found:** open a new terminal and check the installation steps for your system. On Windows, try `py -3.12 --version`; on macOS try `python3.12 --version`; on Linux try `python3 --version`.
- **A different version appears:** use the version-specific command above and select the matching interpreter in VS Code.
- **The script cannot be found:** the terminal is in a different folder, or the filename is misspelled. Open the correct project folder and check the spelling and `.py` ending.
- **VS Code says no interpreter is selected:** install Python separately, then use **Python: Select Interpreter**.
- **The terminal shows a folder listing but not your file:** save the file in the folder open in the terminal, or move the terminal to the file's folder.
- **The `sudo` command asks for a password:** only continue if you recognize and trust the command. Linux may not show characters while you type the password; this is normal.

## Guided exercise

Check which Python version your terminal starts. Write down the exact command you used and the output. Then locate the Python interpreter in VS Code using **Python: Select Interpreter**. Confirm that its version starts with `3.12`.

**Hint:** Windows may have more than one installed version. The `py -3.12` command requests the 3.12 family explicitly.

## Independent exercise

Create a folder called `python-practice`, open it in VS Code, and open a new terminal. Create an empty file called `hello.py`. Use the operating-system command from this chapter to run the file. The expected outcome is no error and no output yet because the file has no instructions.

**Hint:** A script file can run successfully even if it has no visible output. Chapter 4 adds an instruction that displays text.

## Knowledge check

1. In `3.12.10`, which part is the patch number?
2. What does `PATH` help the terminal find?
3. Does the VS Code Python extension include the Python interpreter?
4. Why should you open a new terminal after installing Python?
5. Which command asks Windows to use Python 3.12: `python hello.py` or `py -3.12 hello.py`?

## Worked answers

### Guided exercise

Your precise output depends on the patch version installed. A valid version line begins with `Python 3.12`. In VS Code, select the interpreter whose version begins with `3.12`; choosing the system interpreter and choosing a project environment are both valid if they use the expected Python version.

### Independent exercise

An empty `hello.py` file runs and produces no text. If Python reports that the file cannot be found, check the current folder and the filename.

### Knowledge check answers

1. `10` is the patch number.
2. `PATH` is the list of folders searched for a command's program.
3. No. Install Python separately; the extension connects VS Code to an interpreter.
4. A terminal opened before installation may not yet know about the updated command locations.
5. `py -3.12 hello.py` asks the Windows launcher to use Python 3.12.

## Summary

Python versions help projects agree on which interpreter to use. Install Python from an official source, check its version in a terminal, and choose that interpreter in your editor. `PATH` helps the terminal locate commands. Once the terminal is in the right folder, it can run a `.py` script.

## Official references

- [Python 3.12.10 release and installers](https://www.python.org/downloads/release/python-31210/)
- [Python 3.12: using Python on Windows](https://docs.python.org/3.12/using/windows.html)
- [Python 3.12: using Python on macOS](https://docs.python.org/3.12/using/mac.html)
- [Python 3.12: using Python on Unix platforms](https://docs.python.org/3.12/using/unix.html)
- [Getting started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)

---

[← Chapter 2 — Introduction to Python](02-introduction-to-python.md) · [Next: Chapter 4 — Your First Python Program →](04-your-first-python-program.md)

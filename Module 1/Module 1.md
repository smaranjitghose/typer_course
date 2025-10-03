### Module 1: Getting Started with Typer 

### Topic 1.1: Introduction to Typer

-----

#### **What is a CLI?**

You're a developer managing cloud infrastructure for your team. Every day, you need to deploy applications, check server status, and rotate access keys. Opening a web browser, navigating through multiple pages, clicking buttons, and waiting for page loads becomes tedious. Instead, you open your terminal and type: `cloud-manager deploy --app backend --env production`. Within seconds, your application is deployed. That's the power of **Command-Line Interfaces (CLIs)**.

A **Command-Line Interface (CLI)** is a text-based interface where users interact with software by typing commands. Unlike Graphical User Interfaces (GUIs) that rely on windows, buttons, and menus, CLIs are direct, fast, and easily automated. They're the backbone of developer tools, system administration, DevOps workflows, and automation scripts. From Git to Docker, from AWS CLI to npm, some of the most powerful tools in modern software development are command-line applications.

CLIs excel at tasks requiring speed, precision, and automation. They're scriptable, pipeable, and perfect for remote server management where GUIs aren't available. For developers and technical users, CLIs often represent the most efficient way to work.


<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/Typer -introtocli.jpg.png" width=700>

---


#### **Common CLI Frameworks**

The Python ecosystem offers several frameworks for building CLIs, each with different philosophies:

##### **1. argparse (Standard Library)**

<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/argparse_logo.jpg" width=200>

-   Built into Python's standard library
-   Verbose and requires significant boilerplate
-   Manual setup for every argument and option
-   No built-in type validation

##### **2. Click**


<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/click_logo.png" width =200>


-   Popular, mature framework with decorator-based syntax
-   Powerful but requires more code than Typer
-   Manual type conversion and validation
-   Foundation for many production CLIs

##### **3. Typer**


<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/typer_logo.jpg.png" width=200>


-   Modern, built on top of Click
-   Leverages Python type hints for automatic behavior
-   Minimal code with maximum functionality
-   Built-in validation, help generation, and shell completion

---

#### **What is Typer?**

Every developer has been there: you've written a useful Python script that solves a real problem, but using it requires remembering obscure function names and manually editing variables at the top of the file. Your teammates ask to use it, but they struggle with the setup. What started as a helpful automation tool becomes a maintenance headache.

Typer solves this problem elegantly. It's a modern Python library that transforms your existing functions into professional command-line interfaces with almost no additional code. Created by **Sebastian Ramirez** (the same developer behind FastAPI), Typer leverages Python's type system to automatically generate argument parsing, validation, help text, and error handling. The result? Your useful scripts become shareable, discoverable tools that anyone can use confidently.

Unlike traditional CLI libraries that require verbose configuration and complex argument parsing logic, Typer takes a radically different approach: just add type hints to your existing functions, and let the library handle the rest.


<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/typer-mod1.1.png">


----

#### **Why Choose Typer?**

Typer was designed to solve the pain points of traditional CLI frameworks while maintaining power and flexibility:

**Type Hints Do the Work**: Python's type annotations automatically define your CLI's interface. No need to manually specify types, validation rules, or conversion logic.

**Automatic Help Generation**: Beautiful, comprehensive help messages are generated automatically from your function signatures and docstrings.

**Intuitive API**: If you know Python functions, you know Typer. The learning curve is minimal because Typer follows Python conventions.

**Built-in Validation**: Invalid inputs are caught automatically with helpful error messages—no manual validation code needed.

**Shell Completion**: Tab completion for commands, options, and even custom values works out of the box.

**Progressive Disclosure**: Start simple with a single function, then scale to complex multi-command applications as your needs grow.

----

#### **Comparison with Other Frameworks**


Think of building a CLI like building a house. Different frameworks give you different starting materials. Here's how the main Python CLI frameworks compare:


| Feature           | argparse                          | Click                               | Typer                                |
|-------------------|-----------------------------------|-------------------------------------|--------------------------------------|
| Installation      | Built into Python                 | `pip install click`                 | `pip install typer`                  |
| Learning Curve    | Moderate – lots of setup          | Moderate – decorator syntax         | Easy – just write functions          |
| Code Style        | Manual parser configuration       | Decorator-based                     | Type hints-based                     |
| Boilerplate       | High – verbose setup              | Medium – decorators for each param  | Low – minimal code                   |
| Type Validation   | Manual                            | Manual                              | Automatic from type hints            |
| Help Generation   | Manual configuration              | Semi-automatic                      | Fully automatic                      |
| Editor Support    | Basic                             | Basic                               | Excellent – full autocomplete        |
| Shell Completion  | Manual setup                      | Requires plugin                     | Built-in, automatic                  |
| Modern Python     | No type hints                     | Limited type hints                  | Full type hint integration           |
| Built On          | Standard library                  | Custom implementation               | Click (inherits its power)           |
| Best For          | Simple scripts, no dependencies   | Production CLIs, fine control       | Fast development, modern code        |


##### **The Key Difference:**

Imagine you want a CLI that takes a person's name:

-   **argparse**: "Create a parser. Add an argument called 'name'. Specify it's a string. Add help text. Parse arguments."
-   **Click**: "Add a decorator. Define the argument. Specify it's a string. Add help text."
-   **Typer**: Write this → `def greet(name: str):`

Typer reads your type hint (`str`) and automatically knows how to handle the `name` parameter. No parser setup, no decorators for basic cases, no manual configuration. If you know how to write Python functions, you know how to write Typer CLIs.

---

#### **Key Features of Typer**

Typer is designed around modern Python practices, leveraging standard type hints rather than introducing new syntax. Here's what makes it special:

**1. Just Write Python Functions**

Typer is based entirely on standard Python type declarations—no new syntax to learn. If you know how to write functions with type hints, you already know the basics of Typer. Your function parameters automatically become CLI parameters.

When you write `def deploy(app: str, count: int = 5):`, Typer understands that `app` is required text input and `count` is an optional number with a default of 5. No configuration files, no parser setup—just Python.

**2. Outstanding Editor Support**

Typer was designed with autocomplete everywhere in mind, so you'll rarely need to return to the documentation. As you type your code, your editor (VS Code, PyCharm, etc.) shows you what's available and catches errors before you run anything.

This editor support is something no other CLI library currently provides. You'll know immediately if a variable could be `None`, what type it should be, and what methods are available—all without leaving your code.

**3. Automatic Help That Actually Helps**

Every Typer CLI comes with beautiful, comprehensive help messages automatically generated from your code. Function names become commands, docstrings become descriptions, and type hints become input requirements.

The resulting CLI apps have the professional features of many command-line programs you probably already use, including automatic help options for the main program and all its subcommands. Users can run `your-app --help` and get clear, formatted documentation without you writing a single line of help text.

**4. Shell Completion Out of the Box**

Automatic completion works across all operating systems and shells (Bash, Zsh, Fish, PowerShell), so users can press TAB to see available options or subcommands. This makes your CLI feel polished and professional.

Typer automatically creates `--install-completion` and `--show-completion` options. After users install your tool, they can enable tab completion with one command, and it "just works" for all your commands and options.

**5. Smart Validation Without Code**

Type hints aren't just for show—they provide automatic validation. Declare a parameter as `int` and Typer rejects non-numeric input with a helpful error message. Use `Path` and Typer validates file paths. Create custom types and get custom validation—all without writing validation logic.

**6. Built on Click's Foundation**

Click is one of the most popular tools for building CLIs in Python, and Typer is based on it. You get Click's battle-tested reliability and features, but with simpler code that leverages modern Python. If you ever need Click's advanced features, they're available—Typer doesn't hide them.

**7. Production Ready**

Typer has 100% test coverage, a fully type-annotated codebase, and is used in production applications. It's not an experiment—it's a mature library trusted by developers building real-world tools.

---

#### **When to Choose Typer**

**Perfect for:**

-   **Developer Tools**: Build CLIs for code generation, project scaffolding, or development workflows
-   **DevOps Automation**: Create deployment scripts, infrastructure management tools, or CI/CD utilities
-   **Data Processing**: Command-line tools for ETL pipelines, data validation, or batch processing
-   **System Administration**: Server management, backup utilities, or configuration tools
-   **API Clients**: Command-line interfaces for interacting with web services or APIs

**Not ideal for:**

-   **Interactive TUIs**: Full-screen terminal applications with complex layouts (use Rich/Textual instead)
-   **Non-Python Environments**: If your users don't have Python installed, consider Go or Rust
-   **Extreme Performance**: Startup time matters for sub-millisecond operations (compiled languages are better)

----

#### **What's Next?**

In the following chapters, you'll build increasingly sophisticated CLI applications through hands-on projects. We'll start with basic commands and arguments, then progress to options, multiple commands, advanced validation, and interactive features.

By the end, you'll be able to create production-ready CLI tools that are intuitive to use, easy to maintain, and powerful enough for real-world applications. Whether you're building internal developer tools, automation scripts, or distributable command-line applications, Typer will make the process straightforward and enjoyable.
Let's begin building!

-----

### Topic 1.2: Setup

-----

#### **Prerequisites**

-   Ensure the latest version of [**Python**](https://www.python.org/downloads/) is installed.
-   Ensure [uv](https://docs.astral.sh/uv/getting-started/installation/) is installed.

---

#### **Setting Up Your First Typer Project**

----------

**1. Create a new directory**

```bash
mkdir first-cli
```

----------

**2. Navigate inside the next directory**


```bash
cd first-cli
```

----------

**3. Initialize uv**


```bash
uv init
```


<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/typer-uvinit.png" width=400>

----

This creates the basic project structure but doesn't create a `.venv/` folder until you add your first dependency.

----------

**4. Install Typer**


```bash
uv add typer
```

<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/typer-uv%20add.png" width=600>


----------

**5. Activate the Virtual Environment**

----------

-   **On Linux/Mac:**

```bash
  source .venv/bin/activate
```

-   **On Windows (PowerShell):**

```bash
  .venv\Scripts\Activate.ps1
```

----------

**6. Create a python file called "main.py"**


```python
import typer

def main(name: str):
  print(f"Thanks {name} for your response!")

if __name__ == "__main__":
    typer.run(main)
```

----------

**7. Test your CLI**


```bash
python main.py Saachi
```

Output: `Thanks Saachi for your response!`


<img src ="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/first-cli.png" width=400>

----

You'll see beautifully formatted help text that Typer generated automatically from your function signature and docstring.

----------

Congratulations! 🎉 You have successfully created and run your first Typer CLI application. Your Python function is now a professional command-line tool with argument parsing, help text, and error handling built in.

#### **Next Steps**

In the following chapters, we'll expand this basic structure to handle more complex arguments, options, and build sophisticated multi-command CLI applications. The foundation you've just created will scale to handle enterprise-grade command-line tools while maintaining the same simplicity and elegance.

-----

### Topic 1.3: Your First CLI App
-----

#### **Introduction**

You've learned what Typer is and why it's powerful. Now it's time to build something real. In this chapter, you'll create your first working CLI application—not a "Hello World" toy, but a practical tool you could actually use.

The beauty of Typer is that if you know how to write a Python function, you already know most of what you need. There's no complex framework to master, no configuration files to create, and no new syntax to memorize. You write a function, pass it to `typer.run()`, and you have a CLI. It's that simple.

----

#### **The Absolute Minimum: Python Scripts as CLIs**

Before Typer, turning a Python script into a CLI meant dealing with `sys.argv`, parsing strings manually, and writing validation code. Here's what that looked like:

```python
import sys

if len(sys.argv) < 2:
    print("Error: Please provide a name")
    sys.exit(1)

name = sys.argv[1]
print(f"Hello {name}!")

```

Run it: `python script.py Alice` → `Hello Alice!`

This works, but it's fragile. No type checking, no help messages, no validation. What if someone passes a number instead of a name? What if they forget the argument entirely? You'd need to write all that error handling yourself.

With Typer, the same functionality becomes:

```python
import typer

def greet(name: str):
    print(f"Hello {name}!")

typer.run(greet)

```

That's it. Three lines of actual code. Typer handles argument parsing, type validation, and help generation automatically. Run `python script.py --help` and you get proper documentation for free.

----

#### **Using `typer.run()` for Single-Command Apps**

The `typer.run()` function is your entry point for simple CLI applications. It takes a Python function and turns it into a command-line interface. The pattern is always the same:

1.  Import `typer`
2.  Write a function that does something useful
3.  Call `typer.run(your_function)`

When you call `typer.run()`, Typer inspects your function, looks at its parameters and type hints, and automatically creates a CLI interface that matches. Your function's parameters become the CLI's arguments and options.

This approach is perfect for single-purpose tools: calculators, converters, file processors, or any utility that does one thing well. Later, you'll learn how to build multi-command CLIs, but for many tasks, a single function is all you need.

----

#### **Mini-Project: Age Calculator CLI**

Priya manages registrations for an age-restricted platform, manually calculating ages from birth years for every new user. During busy periods, the mental math becomes tedious and error-prone—she's accidentally approved underage users and rejected valid ones. She needs a simple command-line tool that instantly tells her someone's age from their birth year, eliminating calculation errors and speeding up her workflow.

##### **Project Setup**

Create a new file called `app.py`:

```python
import typer
from datetime import datetime

def check_age(birth_year: int, min_age: int = 18):
    """
    Calculate age from birth year and check eligibility 
    """
    current_year = datetime.now().year
    age = current_year - birth_year

    # Error handling
    if age < 0:
        typer.echo("❌ Birth year cannot be in the future!")
        raise typer.Exit(code=1)

    typer.echo(f"✅ Calculated Age: {age} years")

    # Check platform eligibility
    if age < min_age:
        typer.echo(f"⚠️ Access Denied: User is under {min_age}.")
    else:
        typer.echo(f"🎉 Access Granted: User meets the age requirement ({min_age}+).")

if __name__ == "__main__":
    typer.run(check_age)
```

**Run the app:**

```bash
$ python app.py 1995
You are 30 years old!
```

----

##### **Output**

<img src="https://github.com/smaranjitghose/typer_course/blob/master/images/Module%201/mod1-age.png">

----

#### **Step-by-Step Walkthrough**

Let's break down how this works:

-   **import typer**  
    Typer is a Python library for building simple, intuitive **command-line interfaces (CLIs)** with minimal code.
    
-   **from datetime import datetime**  
    Imports Python’s `datetime` module to work with current dates and times.
    
-   **def check_age(birth_year: int, min_age: int = 18):**  
    Defines the function with two parameters:
    
    -   `birth_year`: Required integer (converted automatically from CLI input).
        
    -   `min_age`: Optional integer (default = 18), representing the minimum allowed age.  
        The docstring explains the purpose: calculate age and check eligibility for a restricted platform.
        
-   **current_year = datetime.now().year**  
    Dynamically fetches the current year.
    
-   **age = current_year - birth_year**  
    Calculates the user’s age.
    
-   **if age < 0:**  
    Handles invalid input (future year).
    
    -   Shows an error ❌ message using `typer.echo()`
        
    -   Exits with `typer.Exit(code=1)` (non-zero signals error).
        
-   **typer.echo(f"✅ Calculated Age: {age} years")**  
    Displays the calculated age back to the user.
   
        
-   **if **name** == "**main**":**  
    Standard Python entry-point check. Ensures CLI runs only when script is executed directly.
    
-   **typer.run(check_age)**  
    Turns the function into a CLI command. Typer automatically handles:
    
    -   Reading command-line arguments
        
    -   Applying type conversion from hints
        
    -   Running the function with correct values

----

#### **Understanding CLI Parameters vs Python Parameters**

This is where Typer's brilliance shines. Let's understand what happens when you run `python age.py 1995`:

**From the Command Line:**

-   The user types: `python age.py 1995`
-   The operating system sees: a script name (`age.py`) and an argument (`"1995"` as text)
-   Everything on the command line is initially a string

**What Typer Does:**

1.  Typer reads `"1995"` as a string from the command line
2.  It looks at your function signature: `birth_year: int`
3.  It sees you want an integer, not a string
4.  It converts `"1995"` → `1995` (the number)
5.  It calls `calculate_age(1995)`

**If Something Goes Wrong:**

```bash
$ python age.py "not a number"
Usage: age.py [OPTIONS] BIRTH_YEAR
Try 'age.py --help' for help.

Error: Invalid value for 'BIRTH_YEAR': 'not a number' is not a valid integer.

```

Typer automatically validates the input and shows a helpful error. You didn't write any validation code—the `int` type hint handled it.

**The Key Insight:**

In a normal Python function call, you write:

```python
calculate_age(1995)  # Already an integer

```

In a CLI, the user types:

```bash
python age.py 1995  # A string "1995"

```

Typer bridges this gap automatically. Your function receives a proper Python integer, not a string, thanks to the type hint. This works for all Python types: `str`, `int`, `float`, `bool`, `Path`, and more.

----

#### **Key Learning Points**

-   **Single-command CLIs** use `typer.run()` to convert a function into a CLI instantly
-   **Type hints** do double duty: they document your code _and_ define CLI behavior
-   **Automatic conversion** happens from command-line strings to Python types
-   **Validation is free**: type hints provide basic validation without extra code
-   **`typer.echo()`** is better than `print()` for CLI output
-   **`typer.Exit()`** lets you stop execution with proper error codes

#### **Conclusion**

You've just built your first Typer CLI application, and you did it by writing a simple Python function. No complex setup, no configuration files, no framework-specific syntax—just Python with type hints.
This is the core pattern you'll use throughout the course: write functions that solve problems, add type hints to describe their inputs, and let Typer handle the CLI mechanics. As your applications grow more complex, Typer grows with you, but the fundamental approach stays the same.
# Python Basic Skills Assessment

Welcome to your Python practical assessment.

In this assessment, you will complete a series of short Python programming questions.

---

## 📁 Files in This Folder

You should see the following files:

```text
README.md
student.py
test_student.py
```

### `student.py`

This is the **ONLY file where you should write your answers**.

### `test_student.py`

This file checks whether your programs are working correctly.

**DO NOT edit, rename, or delete this file.**

### `README.md`

This file contains the instructions for the assessment.

---

# 🚨 IMPORTANT RULE

## DO NOT change the `def question...` lines.

Each question in `student.py` looks similar to this:

```python
def question1():
    pass
```

You must replace:

```python
pass
```

with your Python code.

For example:

```python
def question1():
    print("Hello World")
```

Your code must remain **indented underneath the `def` line**.

---

# ✏️ Completing a Question

You may see a question like this:

```python
# QUESTION 1
#
# Display:
# Welcome to Python

def question1():
    pass
```

You should change it to:

```python
def question1():
    print("Welcome to Python")
```

---

# 💾 SAVE YOUR WORK

Before running the tests, always save your file.

Press:

```text
Ctrl + S
```

If you do not save your file, the tests may check an older version of your code.

---

# 🧪 Running Your Tests

Open the terminal in Visual Studio Code.

You can do this by selecting:

```text
Terminal → New Terminal
```

Then type:

```text
python -m unittest test_student.py -v
```

Press **Enter**.

---

# ✅ If Your Answer Is Correct

You will see:

```text
ok
```

For example:

```text
test_01_question1 ... ok
test_02_question2 ... ok
```

This means those tests passed.

---

# ❌ If Something Is Wrong

You may see:

```text
FAIL
```

or:

```text
ERROR
```

Do not panic.

Read the message carefully and check your code.

Then:

1. Go back to `student.py`.
2. Find the question with the problem.
3. Correct your code.
4. Press `Ctrl + S`.
5. Run the tests again.

---

# 🔁 The Coding Process

Use this process throughout the assessment:

```text
WRITE
  ↓
SAVE
  ↓
TEST
  ↓
FIX
  ↓
SAVE
  ↓
TEST AGAIN
```

---

# 🧰 Python You May Need

You may need to use:

```python
print()
input()
int()
float()
```

---

## Number Operators

```text
+     Addition

-     Subtraction

*     Multiplication

/     Division

//    Whole-number division

%     Remainder

**    Power
```

---

# 🔄 Loops

You may need to use:

```python
for
while
range()
```

## `for` Loop

Use a `for` loop when you know how many times something should repeat.

Example:

```python
for number in range(1, 11):
    print(number)
```

---

## `while` Loop

Use a `while` loop when something should continue until a condition changes.

Example:

```python
password = input("Enter password: ")

while password != "1234":
    password = input("Enter password: ")
```

---

# 📋 Assessment Rules

* Work independently.
* Complete your answers in `student.py`.
* Do not change the `def question...` lines.
* Do not edit `test_student.py`.
* Do not rename the provided files.
* Do not copy another learner's code.
* Do not use AI tools.
* Do not use the internet unless your teacher gives permission.
* You may run the tests more than once.
* Save your work before every test.

---

# ☑️ Before You Submit

Check that:

* [ ] I completed my answers in `student.py`.
* [ ] I did not change any `def question...` lines.
* [ ] My code is indented correctly.
* [ ] I saved my work.
* [ ] I ran the tests.
* [ ] I checked for `FAIL` or `ERROR`.
* [ ] I fixed any errors that I could.
* [ ] I saved my final version.

---

# ⭐ Remember

You are not expected to get everything correct on your first attempt.

Programming involves:

**writing → testing → finding mistakes → fixing them → testing again.**

Most importantly:

## SAVE BEFORE YOU TEST!

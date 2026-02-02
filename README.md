# Obsidian FlashQuiz

A simple markup language to create beautiful quiz and flashcard callouts for [Obsidian](https://obsidian.md/).

Write questions in a simple format, convert them to Obsidian's callout syntax with one command.

## Features

- **7 Question Types**: Multiple Choice, Select All, True/False, Fill in the Blank, Matching, Short Answer, Long Answer
- **Simple Syntax**: Just add `@mc`, `@tf`, etc. before your questions
- **Auto-formatting**: Question numbers get bolded, options formatted, answers nested
- **Matching Shuffle**: Right-side options automatically randomized
- **Works Standalone**: Beautiful collapsible callouts work without any plugins
- **Quiz Generator Compatible**: Output works with [obsidian-quiz-generator](https://github.com/ECuiDev/obsidian-quiz-generator) plugin

## Installation

```bash
# Clone the repository
git clone https://github.com/nazdridoy/obsidian-flashquiz.git

# Or just download flashquiz.py
```

## Usage

```bash
python3 flashquiz.py input.txt > output.md
```

## Quick Reference

| Marker   | Type                  | Answer Format        |
| -------- | --------------------- | -------------------- |
| `@mc`    | Multiple Choice       | `= b`                |
| `@sata`  | Select All That Apply | `= a, c, e`          |
| `@tf`    | True/False            | `= true` / `= false` |
| `@fib`   | Fill in the Blank     | `= answer1, answer2` |
| `@match` | Matching              | Auto from pairs      |
| `@sa`    | Short Answer          | `= text`             |
| `@la`    | Long Answer           | `= text`             |

## Examples

### Multiple Choice

**Input:**
```
@mc 1) Which planet is closest to the Sun?
a) Venus
b) Mercury
c) Mars
d) Earth
= b
```

**Output:**
```markdown
> [!question] **1)** Which planet is closest to the Sun?
> a) Venus
> b) Mercury
> c) Mars
> d) Earth
>> [!success]- Answer
>> b) Mercury
```

**Rendered in Obsidian:**

![MCQ Example](examples/mcq_preview.webp)

---

### True/False

**Input:**
```
@tf 2) HTML is a programming language.
= false
```

**Output:**
```markdown
> [!question] **2)** HTML is a programming language.
>> [!success]- Answer
>> False
```

---

### Fill in the Blank

**Input:**
```
@fib 3) The Battle of `____` was fought in `____`.
= Gettysburg, 1863
```

**Output:**
```markdown
> [!question] **3)** The Battle of `____` was fought in `____`.
>> [!success]- Answer
>> Gettysburg, 1863
```

---

### Matching

**Input:**
```
@match 4) Match the capital to its country.
Tokyo | Japan
Paris | France
Berlin | Germany
Ottawa | Canada
```

**Output:** (Group B is automatically shuffled!)
```markdown
> [!question] **4)** Match the capital to its country.
>> [!example] Group A
>> a) Tokyo
>> b) Paris
>> c) Berlin
>> d) Ottawa
>
>> [!example] Group B
>> n) Germany
>> o) Canada
>> p) Japan
>> q) France
>
>> [!success]- Answer
>> a) -> q)
>> b) -> p)
>> c) -> n)
>> d) -> o)
```

---

### Select All That Apply

**Input:**
```
@sata 5) Which are prime numbers?
a) 2
b) 4
c) 7
d) 9
e) 11
= a, c, e
```

---

### Short/Long Answer

**Input:**
```
@sa 6) Who invented the telephone?
= Alexander Graham Bell invented the telephone in 1876.

@la 7) Explain photosynthesis.
= Photosynthesis is the process by which plants convert sunlight...
```

## Question Number Formatting

Text ending with `)` at the start gets **bolded**:

| Input | Output |
|-------|--------|
| `@mc 1) Question` | `**1)** Question` |
| `@mc ২) Question` | `**২)** Question` |
| `@mc 1. Question` | `1. Question` (no bold) |

## Syntax Rules

| Rule | Format |
|------|--------|
| Marker | `@type` at line start |
| Options | `a)` to `z)` lowercase |
| Answer | `= ` prefix (space after equals) |
| Multiple answers | `= a, c, e` (comma + space) |
| Blanks | \`____\` (backticks + underscores) |
| Matching pairs | `left \| right` (pipe separator) |
| Question separator | Blank line or next `@marker` |

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contributing

Issues and PRs welcome!

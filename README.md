# Progering

An Estonian-language programming education course — lesson slides, code examples, and a hacking/security bootcamp for teaching programming fundamentals to students.

## Motivation

A structured programming circle ("Programmeerimise ring") designed to introduce students to coding through hands-on examples and progressive lessons. The course covers everything from basic algorithms to graphics programming and security awareness.

## Features

- **10+ lesson presentations** — sequential PowerPoint slides covering programming fundamentals
- **Code examples** — practical Python scripts including sorting algorithms and Turtle graphics
- **Hacking bootcamp** — security awareness module with slides and curated resources
- **Advent of Code** — challenge problem attempts for advanced practice

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3 |
| Graphics | turtle (standard library) |
| Presentations | PowerPoint (.pptx) |
| Documentation | Word (.docx), PDF |

## Code Examples

### Bubble Sort
```bash
python3 Koodid/bubblesort1.py
```

### Turtle Graphics
```bash
python3 Koodid/turtle1.py
```
Use `r` to turn shapes and `e` to draw squares.

## Project Structure

```
├── Koodid/                                     # Code examples
│   ├── bubblesort1.py                          # Bubble sort implementation
│   ├── turtle1.py                              # Turtle graphics with keyboard controls
│   └── adventofocode1.txt                      # Advent of Code attempt
│
├── Slaidid/                                    # Lesson slides (I through X)
│   ├── Programeerimise ring I tund.pptx
│   ├── Programeerimise ring II tund.pptx
│   ├── ... (10 lessons)
│   └── 3d.pptx                                # 3D graphics lesson
│
├── Jagatud õpilastega/                         # Shared with students
│   ├── .Programmeerimise ring - iga tund.pptx
│   └── Häkkimine/                              # Hacking/security bootcamp
│       ├── Bootcamp_Slides.pdf
│       └── Kasulikud lingid.docx               # Useful links
│
├── Materjal/                                   # Materials (placeholder)
├── digipäevik.docx                             # Digital diary
└── tundide ideed.docx                          # Lesson ideas
```

## What I Learned

- **Teaching is learning twice** — Preparing structured lessons forced me to understand programming concepts deeply enough to explain them clearly and build up from fundamentals.

- **Practical examples matter** — Students engage more with tangible code (drawing with Turtle, sorting visible arrays) than with abstract theory alone.

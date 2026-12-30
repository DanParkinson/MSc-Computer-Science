# MSc Computer Science

Daniel's notes and code for an MSc in Computer Science. Some older folders are out of date; leave them alone unless asked.

## Current focus: Computer Architecture & Operating Systems

There is an upcoming **open book exam**. Claude writes the documentation for this module, and Daniel uses it to revise and to look things up during the exam. Optimise for finding the right thing quickly and understanding it on one read.

### Structure

```text
content/computer_architecture_os/
  practice_exam.md      exam style, marking advice, checked calculations
  revision_guide/       condensed guide by topic, across all weeks
  week_1_.../ ... week_7_.../
    key_takeaways.md    short summary for quick revision
    content.md          revision notes, definitions, diagrams
    equations.md        formulas and worked calculations
    example_answers.md  model answers to likely exam questions
    quiz.md             module quiz questions with correct answers
    extracts/           source material Daniel adds (read only)
```

- Daniel supplies week names over time. Rename the folder to `week_<n>_<topic_in_snake_case>` with `git mv` (plain move if untracked), then update the title or topic line in every file and any links to the folder.
- Every week has the same five Markdown files and an `extracts/` folder. Fill in `quiz.md` and `key_takeaways.md` as Daniel sends each quiz and lesson summary.
- Keep to these files unless asked for more.
- Do not fill in a week until Daniel gives its topic or material.

### The exam

- `practice_exam.md` holds the practice exam's style, the marker's advice and checked calculations. Read it before working on any week.
- Questions are long and multi-part: a calculation or explanation first, then "critically analyse" and "critically evaluate" with trade-offs. Prioritise content that supports this.
- When a week covers one of the practice questions, write a full model answer in that week's `example_answers.md`, within the suggested word count, and link to it from `practice_exam.md`.
- Keep background, such as computer history, to a few lines.

### Revision guide, not course notes

- Write only what Daniel needs to know to answer exam questions. Distil the module material; never copy or paraphrase it section by section.
- Leave out course admin: introductions, activities, quizzes, reading lists, video references, learning outcome lists, "this week we will...".
- Use learning outcomes to decide what is examinable, then write the knowledge itself.
- Daniel pastes material in stages. Merge each new piece into the existing topics rather than appending it, and cut anything it makes redundant.

### What goes where

**content.md**
- Start with a linked contents list. Put the most examinable topics first and background last.
- For each major topic, cover the limitation, ways to reduce it and their trade-offs.
- One `##` heading per topic, named with the term Daniel would search for in the exam.
- Start each topic with a plain definition, then how it works, then why it matters or its trade-offs.
- Use tables for comparisons, and Mermaid or ASCII `text` blocks for diagrams.

**equations.md**
- For each calculation: the formula, what every symbol means with units, when to use it, then a worked example showing every step.
- Show unit conversions explicitly. Module convention: follow the question first; otherwise data sizes default to binary (often written KB, MB, GB). Binary for memory capacity, addressing and mapping; decimal for data rates, disk storage, frequency and FLOPS.
- Check arithmetic by running it, not by eye.
- If a week has no calculations, say so in the file.

**example_answers.md**
- For each entry: the question, a model answer in exam-ready prose, then the key points a marker would look for.
- Include marks only when the source gives them. Label questions Claude made up as practice questions, and real or past ones with their source.

**key_takeaways.md**
- One `##` heading per lesson. Put the module's own takeaways first, then anything else essential under "Also know".
- One or two sentences per point. State the fact itself, not that the topic is important, and link to the section in `content.md`.
- This is the only summary for the week. Do not add another to `content.md`.
- Make sure `content.md` covers every takeaway.

**revision_guide/**
- One file per topic, `formulas.md`, and a `README.md` index. This is for learning, so keep it much shorter than `content.md`.
- Bullets and small tables, with just enough context to understand each point. Link each section to its detail.
- When a week's notes change, update the matching topic.

**quiz.md**
- Module quiz questions with the correct answers only; leave out the incorrect options. Group them by quiz.
- Quiz questions show what the module expects Daniel to know, so make sure `content.md` covers each one.
- Reword a question if it makes no sense without its options.

### Accuracy

- The core module text is "From Architectures to Operating Systems" (Chris Crispin-Bailey). "Computer Organization and Architecture" is the second set text. Use their terminology.
- Module material Daniel provides takes priority over general knowledge. If the two conflict, follow the module's convention and flag the difference.
- If something is uncertain or missing from the material, tell Daniel rather than filling the gap silently.

## Style

- British English, short sentences, Markdown.
- Write maths as `$...$` and `$$...$$`, which render in VS Code and GitHub. Older notes use `\[...\]`; do not copy that.
- New folders and files use `snake_case`.

## Repo

- `content/data_structures/`, `content/algorithms/`: earlier Data Structures & Algorithms module.
- `content/dba/`: data analysis assignments.
- `content/books/`: reference PDFs.
- Python 3.14+, managed with `uv` (`uv run ...`).
- Only commit when asked.

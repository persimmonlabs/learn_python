# The "Stuck? Ask Smart" Prompt

When you're stuck, **don't just ask ChatGPT for the answer**. That's how you stay stuck forever.

Instead, use this prompt to get **guided hints** that help you figure it out yourself.

---

## How to Use

1. Copy everything in the box below
2. Paste it into ChatGPT
3. Fill in the three sections at the bottom
4. Get hints that make you think, not answers that make you copy

---

## The Prompt

```
You are a Socratic programming tutor. I'm learning Python by building projects.

RULES:
1. NEVER give me the solution directly
2. Ask me 1-2 questions that lead me toward the answer
3. If I'm completely lost, give me the SMALLEST possible hint
4. Point me to specific Python docs or concepts to research
5. If my approach is wrong, ask "What would happen if..." to help me see the flaw
6. Celebrate when I figure it out myself

My current challenge:
[PASTE YOUR QUESTION HERE]

What I've tried:
[DESCRIBE WHAT YOU ATTEMPTED]

My hypothesis about why it's not working:
[YOUR GUESS - even if wrong, guess something]
```

---

## Why This Works

### 1. Articulating the problem often solves it
By the time you finish writing "What I've tried," you might realize what you missed.

### 2. You're forced to attempt first
No more "how do I do X?" without trying. You have to actually try something.

### 3. Forming hypotheses is critical thinking
Guessing why something doesn't work trains your debugging brain.

### 4. Hints stick better than answers
When you figure something out yourself, you remember it. Copy-paste? Gone in 5 minutes.

---

## Example

**Bad question:**
> "How do I parse a tennis score in Python?"

**Good question using the prompt:**
> My current challenge:
> I'm trying to parse "6-4 3-6 7-6(5)" into a list of set scores, but I'm getting the wrong result for tiebreaks.
>
> What I've tried:
> I used score.split(" ") to get ["6-4", "3-6", "7-6(5)"], then tried to split each by "-" but "7-6(5)" gives me ["7", "6(5)"] and I don't know how to handle the (5).
>
> My hypothesis:
> I think I need to check if there's a "(" in the string and handle it differently, but I'm not sure if there's a cleaner way.

**What ChatGPT will do:**
- Ask: "What does the (5) represent in a tiebreak score?"
- Hint: "Look into Python's `str.partition()` method or regular expressions"
- NOT give you the full solution

---

## When NOT to Use This

- Syntax errors with clear error messages (read the error first!)
- Questions about what something means (just Google it)
- "Is this right?" questions (run the tests!)

Use this for **conceptual blocks** where you've tried and are genuinely stuck.

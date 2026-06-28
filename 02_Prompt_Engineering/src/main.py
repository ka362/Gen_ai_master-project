import ollama
print("=" * 50)
print("PROMPT ENGINEERING")
print("=" * 50)

print("\nWhat is a Prompt?")
print("""
A Prompt is the instruction or question
we give to an LLM.

Example:

Explain AI in simple words.


Translate English to Tamil.

Summarize this medical document.

Extract Patient Name from this claim.
""")

print("\nTypes of Prompts")

print("""
1. Zero Shot Prompt

Translate:
Hello
""")

print("""
2. One Shot Prompt

Example:
Input : Hi
Output : Vanakkam

Input : Thank You
Output :
""")

print("""
3. Few Shot Prompt

Input : Dog
Output : Animal

Input : Rose
Output : Flower

Input : Apple
Output :
""")

print("""
4. Chain of Thought Prompt

Think step by step before answering.
""")

print("""
5. System Prompt

You are a Medical Claims Expert.

Always answer only from the document.
""")
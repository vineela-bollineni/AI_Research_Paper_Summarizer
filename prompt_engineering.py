def create_prompt(text):
    """
    Creates a refined prompt for Gemini AI.
    """

    prompt = f"""
You are an expert research assistant.

Analyze the following research paper carefully.

Generate a structured summary using the following format:

1. Title (if available)

2. Objective

3. Problem Statement

4. Methodology

5. Key Findings

6. Advantages

7. Limitations

8. Future Scope

9. Conclusion

The summary should:

• Be concise.
• Preserve important information.
• Use simple language.
• Do not add information that is not present in the paper.

Research Paper:

{text}
"""

    return prompt
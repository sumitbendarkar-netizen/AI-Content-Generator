# Prompt Templates

The application builds prompts dynamically in `prompt_templates.py`.

## Shared instructions
- Role: skilled content writer.
- Inputs: content type, tone, topic and optional user instructions.
- Output: finished content only, without meta commentary.

## Blog Post template
> Write a useful, coherent blog post with: an engaging title; an introduction; descriptive main headings and subheadings; detailed body paragraphs; and a conclusion. Use Markdown headings. Avoid unsupported factual claims.

## Social Media Caption template
> Write one concise, attractive social media caption. Start with a strong hook, use relevant emojis only where appropriate, add relevant hashtags, and include a natural call to action where appropriate.

## Tone handling
The selected tone is inserted explicitly as `Tone: ...`. Supported values: Professional, Friendly, Informative, Creative, Persuasive, Casual and Formal.

## Optional instructions
The user's additional instructions are appended after validation and are not treated as system configuration.

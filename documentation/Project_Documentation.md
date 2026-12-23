# AI Content Generator — Project Documentation

## 1. Introduction
AI Content Generator is a Python and Streamlit application that drafts blog posts and social media captions from a user topic, selected tone, and optional instructions.

## 2. Problem statement
Writing content for different platforms and audiences can take time. This tool provides a simple interface for producing a first draft that a person can review and edit.

## 3. Objectives
- Generate two common content formats.
- Let the user influence style through seven tones.
- Support regeneration and refinement.
- Display readable output and text metrics.
- Handle configuration and service failures safely.

## 4. Functional requirements
Topic, content type and tone inputs; AI generation; regeneration; refinement; content display; word/character metrics; session history; text download.

## 5. Non-functional requirements
Readable interface, clear errors, environment-based secret handling, modular code, and automated tests.

## 6. Technologies
Python, Streamlit, OpenAI Python SDK, python-dotenv, pytest, Markdown and CSS.

## 7. System architecture
Browser UI (Streamlit) → application logic (`app.py`) → prompt builder (`prompt_templates.py`) → OpenAI client (`content_generator.py`) → OpenAI API. Configuration is loaded by `config.py` from environment variables / `.env`. Tests replace the remote client with mocks.

## 8. Folder structure
- `app.py`: Streamlit user interface and session state.
- `content_generator.py`: API calls, refinement and metrics.
- `prompt_templates.py`: validated, content-specific prompts.
- `config.py`: supported choices and environment configuration.
- `tests/`: unit and mocked integration tests.
- `sample_outputs/`: illustrative example drafts.
- `documentation/`: project, testing, prompt and sample documentation.
- `screenshots/`: reserved for verified UI captures.

## 9. Working methodology
Inputs are validated, a content-specific prompt is assembled, and the OpenAI chat completion endpoint is called. The returned text is checked for emptiness and shown to the user. Refinement sends the current draft plus the user's revision instructions as a new request.

## 10. AI integration
The application uses the OpenAI Python SDK. `OPENAI_API_KEY` is read from `.env`; the key is never stored in source. The default model is `gpt-4o-mini`, configurable using `OPENAI_MODEL`. API failures are converted into actionable messages.

## 11. Prompt engineering
Prompts specify role, topic, format, tone, structure and output constraints. Separate structures are used for blog posts and captions. User instructions are appended as a separate field.

## 12. Important Python files
See sections 7 and 11. `app.py` contains interface/session behavior; `content_generator.py` isolates service calls; `prompt_templates.py` validates and builds prompts; `config.py` centralizes configuration.

## 13. Installation
Use the Windows PowerShell commands in the root README. Python 3.10+ is recommended.

## 14. API key configuration
Copy `.env.example` to `.env` and set `OPENAI_API_KEY` to a key from your OpenAI account. Never paste the key into source code or upload `.env` to GitHub. Restart Streamlit after changing it.

## 15. Execution
Run `streamlit run app.py` from the project directory.

## 16. Testing methodology
Pytest exercises prompt construction, input validation, metrics, generation, refinement, missing-key behavior and service errors. Remote calls are mocked.

## 17. Actual test results
See `Testing_Report.md`. Test outcomes are recorded from the executed local test run. Mocked tests do not establish live API availability.

## 18. Sample outputs
See `Sample_Outputs.md` and `sample_outputs/`. These examples are offline illustrative drafts, not live API responses.

## 19. Screenshots
A screenshot should be captured from the locally running Streamlit app on the target computer. This delivery does not include a verified browser screenshot; see limitations below.

## 20. Limitations
Live generation requires a valid OpenAI key, network access and available API quota. The app does not guarantee factual accuracy; users should review generated content. Copy-to-clipboard is browser-native selection/copy rather than a custom clipboard integration. No verified browser screenshot was captured in this build environment.

## 21. Future enhancements
Add user accounts, persistent database history, export to PDF/DOCX, additional providers, language selection, content length controls, and a dedicated clipboard component.

## 22. Conclusion
The project provides a modular, testable Streamlit implementation of the requested content generation workflow. Automated tests validate local logic with mocked AI responses.

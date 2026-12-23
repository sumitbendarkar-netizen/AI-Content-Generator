# Testing Report

**Execution:** `python -m pytest -q`  
**Result:** 16 passed, 0 failed.  
**Environment note:** The isolated virtual-environment dependency installation could not complete because package-index network access was unavailable. The test suite was therefore executed with the preinstalled Python/pytest environment. `openai` and `streamlit` were not installed in that environment. Python syntax compilation passed. Tests use mocked API responses; live AI calls and interactive browser behavior were not verified.

| Test ID | Test Description | Expected Output | Actual Output | Status |
|---|---|---|---|---|
| TC-01 | Blog post generation with mocked response | Returns generated blog text | Returned expected mocked blog text | PASSED |
| TC-02 | Social caption generation with mocked response | Returns caption text | Returned expected mocked caption | PASSED |
| TC-03 | Empty topic handling | Raises clear ValueError | ValueError raised | PASSED |
| TC-04 | Invalid content type handling | Rejects unsupported type | ValueError raised | PASSED |
| TC-05 | Tone selection | Selected tone appears in prompt | Persuasive tone present in request prompt | PASSED |
| TC-06 | Word count | Accurate whitespace-delimited count | 3 words returned for test input | PASSED |
| TC-07 | Character count | Accurate character count | 4 characters returned for test input | PASSED |
| TC-08 | Content refinement | Sends revision request and returns result | Mocked revised content returned | PASSED |
| TC-09 | Missing API key | Raises helpful configuration error | Configuration error raised | PASSED |
| TC-10 | API/network failure | Converts exception to readable error | Network error message raised | PASSED |
| TC-11 | Blog prompt structure | Includes title, headings and conclusion guidance | Required instructions present | PASSED |
| TC-12 | Caption prompt structure | Includes hook and hashtags guidance | Required instructions present | PASSED |
| TC-13 | Additional instructions | Adds user instructions to prompt | Instruction text present | PASSED |
| TC-14 | Invalid tone | Rejects unsupported tone | ValueError raised | PASSED |
| TC-15 | Empty metrics | Returns zero counts | Both counts returned zero | PASSED |
| TC-16 | None metrics | Handles None safely | Both counts returned zero | PASSED |

## Additional checks
- Python syntax compilation: passed (`py_compile`).
- Live OpenAI API integration: not tested; valid API credentials and network access are required.
- Streamlit server/browser launch: not tested in this environment because Streamlit could not be installed without package-index access.
- Browser clipboard button: implemented, but browser permission behavior remains to be verified locally.
- No screenshot is claimed as captured.

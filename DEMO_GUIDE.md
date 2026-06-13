# AI QA Gatekeeper - Demo Guide

## 📋 Project Overview

**AI QA Gatekeeper** is an automated test blueprint generation and PR analysis system that helps engineering teams ensure comprehensive test coverage.

### Two Main Endpoints:

1. **Generate Blueprint** (`POST /api/generate-blueprint`)
   - Input: Feature title, description, and acceptance criteria
   - Output: Structured test blueprint with test cases, types (UT/IT), priorities, and automation hints
   - Use case: Plan tests for new features

2. **Analyze PR** (`POST /api/analyze-pr`)
   - Input: PR details, code diff, and test blueprint
   - Output: Coverage analysis, missing tests, risk assessment
   - Use case: Validate PR against test requirements

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+ (3.14 recommended)
- Virtual environment set up and activated
- All dependencies installed (`pip install -r app/requirements.txt`)

### Start the API Server

```bash
cd C:\REPOs\git init ai-qa-gatekeeper
uvicorn app.main:app --reload --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

---

## 🧪 Testing Methods

### Method 1: Interactive HTML Demo (Recommended for Learning)

1. Open `demo.html` in your browser:
   - Double-click the file, OR
   - Drag to browser, OR
   - Use File → Open in your browser

2. Features:
   - ✅ Pre-filled example data (save time!)
   - ✅ Beautiful UI with real-time feedback
   - ✅ Automatic API status checking
   - ✅ Response time tracking
   - ✅ Color-coded success/error responses
   - ✅ Must generate blueprint BEFORE analyzing PR (enforced by UI logic)

3. Workflow:
   ```
   Step 1: Click "Generate Blueprint" button
            ↓
   Step 2: See the generated test cases in the response
            ↓
   Step 3: Click "Analyze PR" button
            ↓
   Step 4: See coverage analysis and missing tests
   ```

---

### Method 2: Postman Collection

1. **Import into Postman:**
   - Open Postman Desktop App
   - Click "Import" (top-left)
   - Select `AI-QA-Gatekeeper.postman_collection.json`
   - Click "Import"

2. **Available Requests:**
   - `Generate Blueprint` - Full example with real feature
   - `Analyze PR` - PR analysis with complete diff
   - `Simple Blueprint - Feature Toggle` - Shorter example
   - `Simple PR Analysis with minimal diff` - Quick demo

3. **How to Use:**
   - Select a request from the left sidebar
   - Review the pre-filled request body
   - Click "Send"
   - See response formatted in the right panel
   - Modify body and send again to test variations

4. **Tips:**
   - Copy the UUID from a Blueprint response
   - Use it in subsequent PR analysis requests
   - Try the "Simple" variants for quicker demos

---

### Method 3: Command Line (curl or PowerShell)

#### Generate Blueprint:
```powershell
$body = @{
    title = "User Authentication"
    description = "Implement OAuth 2.0 with Google and GitHub"
    acceptance_criteria = "Users can login, logout, sessions persist 24 hours"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/generate-blueprint" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

#### Analyze PR:
```powershell
$body = @{
    pr_title = "Fix: OTP validation"
    pr_description = "Fixed OTP expiry logic"
    diff = "--- a/auth.py`n+++ b/auth.py`n@@ Fix details..."
    blueprint = @{
        blueprint_id = "bp-001"
        tests = @(
            @{id="T1"; title="OTP validation"; type="UT"}
        )
    }
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/analyze-pr" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

---

### Method 4: Direct Browser API Docs

Open in browser: **http://127.0.0.1:8000/docs**

- Interactive Swagger UI
- Try endpoints directly in browser
- See request/response schemas
- Auto-generated API documentation

---

## 📊 Example Workflow

### Scenario: Test a Password Reset Feature

1. **Generate Blueprint:**
   ```json
   {
     "title": "Password Reset with OTP",
     "description": "Users should be able to reset password via OTP sent to email",
     "acceptance_criteria": "OTP expires in 10 min, max 3 attempts, complex password required"
   }
   ```
   
   **Response includes:** Test cases T1 (Valid OTP flow), T2 (OTP expiry), etc.

2. **Developer sends PR** with code fixes to OTP validation

3. **Analyze PR:**
   ```json
   {
     "pr_title": "Fix: OTP validation in password reset",
     "pr_description": "Fixes OTP expiry check",
     "diff": "[actual code changes]",
     "blueprint": "[from step 1]"
   }
   ```
   
   **Response includes:**
   - `missing_ut_tests`: Unit tests not covered by PR
   - `missing_it_tests`: Integration tests not covered
   - `risk_score`: 60/100
   - Coverage map for each test

---

## 🎯 File Locations

```
ai-qa-gatekeeper/
├── demo.html                                    ← Open this in browser!
├── AI-QA-Gatekeeper.postman_collection.json    ← Import into Postman
├── app/
│   ├── main.py                    ← FastAPI app
│   ├── api/
│   │   ├── routes.py              ← API endpoints
│   │   └── services/
│   │       ├── llm_client.py      ← Mock LLM calls (TODO: integrate OpenAI)
│   │       └── parser.py          ← Test parser
├── tests/
│   ├── test_blueprint_api.py      ← API tests
│   └── test_pr_analyzer.py        ← Analysis tests
└── requirements.txt               ← Dependencies
```

---

## 🔧 Configuration

### Environment Variables
Create `.env` file in root:
```
OPENAI_API_KEY=your_key_here
```

Currently using stub responses. To enable real LLM calls, update `app/api/services/llm_client.py` with OpenAI integration (see TODO comments).

---

## 🧪 Run Tests

```bash
# All tests
pytest

# Specific test
pytest tests/test_blueprint_api.py -v

# With coverage
pytest --cov=app tests/
```

Current status: ✅ All tests passing

---

## 📈 Response Examples

### Blueprint Response:
```json
{
  "blueprint_id": "bp-001",
  "tests": [
    {
      "id": "T1",
      "title": "Valid OTP flow",
      "type": "UT",
      "priority": "high",
      "steps": ["request reset", "receive otp", "submit otp"],
      "expected": "password reset success",
      "automation_hint": "unit test for otp validation"
    }
  ],
  "summary": "Generated blueprint"
}
```

### PR Analysis Response:
```json
{
  "changed_modules": ["auth.py"],
  "coverage_map": {
    "T1": false,
    "T2": false
  },
  "missing_ut_tests": ["T1"],
  "missing_it_tests": ["T2"],
  "potential_bugs": [],
  "risk_score": 60
}
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "API not responding" | Make sure server is running on port 8000 |
| CORS errors | CORS middleware is enabled in `main.py` |
| Module not found | Run `pip install -r app/requirements.txt` |
| Tests failing | Run `pytest -v` to see detailed output |
| Port 8000 already in use | Kill process or use different port: `--port 8001` |

---

## ✨ Next Steps

- [ ] Integrate real OpenAI API calls in `llm_client.py`
- [ ] Add database storage for blueprints and PR analyses
- [ ] Implement user authentication
- [ ] Add more test case types and patterns
- [ ] Create CI/CD integration for automatic PR analysis
- [ ] Build mobile app frontend

---

## 📞 Support

- API Docs: http://127.0.0.1:8000/docs
- Server Logs: Check terminal running uvicorn
- Tests: Run `pytest -v` for detailed test output

---

**Made with ❤️ for better QA practices**


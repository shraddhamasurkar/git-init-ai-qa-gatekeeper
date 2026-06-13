# 🚀 AI QA Gatekeeper - Quick Reference

## 5-Second Start
```bash
# Terminal already has server running? Perfect! Skip to step 2.

# Step 1: Start API (if not running)
uvicorn app.main:app --reload --port 8000

# Step 2: Open demo in new terminal/browser
start demo.html
# or manually open demo.html from file explorer
```

---

## API Endpoints

### 📋 Generate Blueprint
```
POST http://127.0.0.1:8000/api/generate-blueprint
Content-Type: application/json

{
  "title": "User Authentication",
  "description": "OAuth 2.0 with Google and GitHub",
  "acceptance_criteria": "Login, logout, 24hr sessions"
}
```

**Response:** Test blueprint with test cases, types, priorities, automation hints

---

### 🔍 Analyze PR
```
POST http://127.0.0.1:8000/api/analyze-pr
Content-Type: application/json

{
  "pr_title": "Fix OTP validation",
  "pr_description": "Fixed expiry check",
  "diff": "--- a/auth.py\n+++ b/auth.py\n...",
  "blueprint": { /* from generate-blueprint response */ }
}
```

**Response:** Coverage analysis, missing tests, risk score

---

## Demo Options

| Option | How | Best For |
|--------|-----|----------|
| 🌐 **HTML Demo** | Open `demo.html` in browser | Learning, visual learners, quick demos |
| 📬 **Postman** | Import `AI-QA-Gatekeeper.postman_collection.json` | Integration testing, API development |
| 📖 **Swagger UI** | Visit http://127.0.0.1:8000/docs | Documentation, schema exploration |
| 🖥️ **CLI** | Use curl/PowerShell commands | Scripting, automation |

---

## Workflow

```
1. Generate Blueprint
   Fill in: Title, Description, Acceptance Criteria
   Get: Test cases (T1, T2, T3...)
   
2. Write Code / Send PR
   Developer modifies code
   
3. Analyze PR
   Input: PR details, git diff, blueprint from step 1
   Get: Coverage gaps, missing tests, risk score
   
4. Decision
   If risk_score < 50 → Merge PR ✅
   If risk_score >= 50 → Request more tests ⚠️
```

---

## File Guide

```
demo.html                              ← Start here! Open in browser
AI-QA-Gatekeeper.postman_collection.json ← Import into Postman
DEMO_GUIDE.md                          ← Full documentation
QUICK_REFERENCE.md                     ← This file
```

---

## Test Examples

### Example 1: Password Reset
```json
Title: "Password Reset"
Description: "OTP-based password reset"
Criteria: "OTP expires in 10 min, max 3 attempts"
```

### Example 2: Feature Toggle
```json
Title: "Feature Toggle System"
Description: "Dynamic feature flags"
Criteria: "Create flags, toggle via admin, auto-cache"
```

### Example 3: API Rate Limiting
```json
Title: "API Rate Limiting"
Description: "Limit requests per user per minute"
Criteria: "1000 req/min, return 429 status, clear error msg"
```

---

## Status Indicators

| Indicator | Meaning |
|-----------|---------|
| ✓ Connected | API is running and responding |
| ✗ Offline | API is not reachable |
| ⏱️ 45ms | Response time is good |
| ⏱️ 500ms+ | Response is slow (might be timeout) |

---

## Common Issues

```
❌ "Cannot POST /api/generate-blueprint"
→ Make sure blueprintForm has all 3 fields filled

❌ "API not responding"
→ Check if uvicorn is running (should see in terminal)

❌ "Must generate blueprint first"
→ Click "Generate Blueprint" button before analyzing PR

❌ Port 8000 in use
→ Use uvicorn app.main:app --port 8001
```

---

## Run Tests

```bash
# All tests
pytest

# Verbose output
pytest -v

# With coverage
pytest --cov=app
```

**Current Status:** ✅ 2 tests passing

---

## API Response Times

- 🟢 < 100ms: Excellent
- 🟡 100-500ms: Good
- 🔴 > 500ms: Slow/Check logs

---

## Architecture

```
User Request
    ↓
demo.html / Postman
    ↓
FastAPI (app/main.py)
    ↓
Routes (app/api/routes.py)
    ↓
Services (app/api/services/)
    ├─ llm_client.py (Mock LLM)
    └─ parser.py (Test analysis)
    ↓
Response JSON
```

---

## Integration Ready

- ✅ Docker support (see Dockerfile)
- ✅ CORS enabled (all origins)
- ✅ Async operations
- ✅ Structured responses
- ✅ Error handling
- ⏳ OpenAI integration ready (see TODO in llm_client.py)

---

## Pro Tips

💡 **Tip 1:** Pre-fill body with real examples for faster demos
💡 **Tip 2:** Save responses to track trends over time
💡 **Tip 3:** Use same blueprint for multiple PR analyses
💡 **Tip 4:** Adjust content-type to application/json
💡 **Tip 5:** Monitor response times for performance

---

Made with ❤️ for better QA automation


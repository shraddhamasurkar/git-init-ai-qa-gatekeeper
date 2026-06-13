# 📚 Sample Features Guide & Demo Instructions

## Overview

This guide explains how to use the sample features, test cases, PR diffs, and dependencies for demoing the AI QA Gatekeeper system.

---

## 📁 Sample Files Structure

```
samples/
├── sample_feature.json           (10 features, updated)
├── sample_test_cases.json        (NEW: 25+ test cases)
├── sample_pr_diffs.txt           (NEW: 5 sample PRs)
├── dependencies_config.json      (NEW: 52 packages)
└── sample_pr_diff.txt            (Original single example)
```

---

## 🎯 Demo Workflow with Samples

### Step 1: Generate Test Blueprint from Sample Feature

**Using demo.html:**
1. Open `demo.html` in browser
2. In "Generate Blueprint" section:
   - Copy feature title from `sample_feature.json`
   - Example: "Password reset via email OTP"
3. Paste description and criteria
4. Click "Generate Blueprint"
5. View generated tests in response

**Using Postman:**
1. Import `AI-QA-Gatekeeper.postman_collection.json`
2. Select "Generate Blueprint" request
3. Update body with sample feature data:
   ```json
   {
     "title": "Two-Factor Authentication with App",
     "description": "Enable users to secure accounts with authenticator app (TOTP)",
     "acceptance_criteria": "Generate QR code; Validate TOTP; Support backup codes"
   }
   ```
4. Click "Send"

---

### Step 2: Review Generated Test Cases

The API responds with a blueprint containing tests like:
- Test ID, Title, Type (UT/IT), Priority
- Test Steps
- Expected Results
- Automation Hints

Example response structure:
```json
{
  "blueprint_id": "bp-001",
  "tests": [
    {
      "id": "T1",
      "title": "User successfully receives OTP via email",
      "type": "UT",
      "priority": "high",
      "steps": ["..."],
      "expected": "Email received with valid OTP",
      "automation_hint": "Mock email service"
    }
  ]
}
```

---

### Step 3: Analyze PR Against Blueprint

**Using demo.html:**
1. After generating blueprint (Step 1)
2. In "Analyze PR" section:
   - Copy PR diff from `sample_pr_diffs.txt`
   - Example: Password reset OTP implementation
3. Paste PR details and diff
4. Use the blueprint from Step 1
5. Click "Analyze PR"
6. View coverage analysis

**Using Postman:**
1. Use "Analyze PR" request from collection
2. Update body with:
   ```json
   {
     "pr_title": "Implement password reset OTP",
     "pr_description": "Added OTP generation and validation",
     "diff": "[paste from sample_pr_diffs.txt]",
     "blueprint": { "[use response from Step 1]" }
   }
   ```
3. Click "Send"

---

## 📊 Sample Features Detail

### Feature 1: Password Reset via Email OTP
**File:** `sample_feature.json[0]`

Test Cases Available (5):
- TC-001-001: User receives OTP via email
- TC-001-002: OTP expires after 10 minutes
- TC-001-003: Invalid OTP rejected after 3 attempts
- TC-001-004: New password meets complexity
- TC-001-005: Session invalidated after change

Dependencies: `python-otp==2.8.0`, `redis==5.0.0`

---

### Feature 2: Two-Factor Authentication with App
**File:** `sample_feature.json[1]`

Test Cases Available (5):
- TC-002-001: QR code generated
- TC-002-002: 6-digit TOTP validated
- TC-002-003: Backup codes work
- TC-002-004: Account locked after 5 failures
- TC-002-005: SMS fallback available

Dependencies: `pyotp==2.9.0`, `qrcode==7.4.2`

---

### Feature 3: User Profile Management
**File:** `sample_feature.json[2]`

Test Cases Available (5):
- TC-003-001: Email uniqueness enforced
- TC-003-002: Phone validation
- TC-003-003: Profile picture upload limits
- TC-003-004: Changes logged
- TC-003-005: Confirmation email sent

Dependencies: `werkzeug==3.0.0`, `pillow==10.0.0`

---

### Feature 4: Session Management
**File:** `sample_feature.json[3]`

Test Cases Available (5):
- TC-004-001: Session timeout after 30 min
- TC-004-002: Max 5 concurrent sessions
- TC-004-003: Automatic logout on anomaly
- TC-004-004: Activity log visible
- TC-004-005: Device fingerprinting

Dependencies: `ua-parser==0.16.1`, `redis==5.0.0`

---

### Feature 5: Role-Based Access Control
**File:** `sample_feature.json[4]`

Test Cases Available (5):
- TC-005-001: Admin full access
- TC-005-002: Manager team-only access
- TC-005-003: User read-only access
- TC-005-004: Permission inheritance
- TC-005-005: Change audit trail

Dependencies: `enum34==1.1.10`, `sqlalchemy==2.0.20`

---

## 🔧 Using Dependencies Configuration

**File:** `dependencies_config.json`

### View all dependencies for a feature:
```json
{
  "feature-001-password-reset": {
    "packages": ["python-otp==2.8.0", "redis==5.0.0"],
    "services": ["email-service", "cache-service"]
  }
}
```

### Install dependencies for specific feature:
```bash
pip install python-otp==2.8.0 redis==5.0.0
```

### Install all dependencies:
```bash
pip install fastapi uvicorn[standard] pydantic python-dotenv httpx \
  python-otp redis smtplib pyotp qrcode pillow twilio \
  werkzeug python-magic ua-parser python-geoip enum34 \
  slowapi celery firebase-admin pandas openpyxl boto3 \
  elasticsearch whoosh python-json-logger pytest \
  pytest-asyncio pytest-cov pytest-mock faker \
  black flake8 isort mypy
```

---

## 📝 Sample Test Cases Structure

Each test case includes:
- **ID**: Unique identifier (TC-XXX-YYY)
- **Title**: Clear test description
- **Type**: UT (Unit Test) or IT (Integration Test)
- **Priority**: high/medium/low
- **Steps**: Numbered test steps
- **Expected Result**: Expected outcome
- **Automation Hint**: Suggestion for automation

Example:
```json
{
  "id": "TC-001-001",
  "title": "User successfully receives OTP via email",
  "type": "UT",
  "priority": "high",
  "steps": [
    "User enters email on reset page",
    "System validates email exists",
    "System generates 6-digit OTP",
    "System sends email with OTP",
    "User receives email within 30 seconds"
  ],
  "expected_result": "Email received with valid OTP",
  "automation_hint": "Mock email service, verify OTP format"
}
```

---

## 🔄 Using Sample PR Diffs

**File:** `sample_pr_diffs.txt`

Includes 5 sample pull requests:

1. **Password Reset OTP Implementation**
   - Adds: `auth/password_reset.py`
   - Dependencies: `python-otp`, `redis`

2. **Two-Factor Authentication**
   - Adds: `auth/totp_service.py`
   - Dependencies: `pyotp`, `qrcode`

3. **User Profile Management**
   - Adds: `user/profile.py`
   - Dependencies: `werkzeug`

4. **Session Management**
   - Adds: `auth/session_manager.py`
   - Dependencies: `ua-parser`

5. **RBAC Implementation**
   - Adds: `authorization/rbac.py`
   - Dependencies: `enum34`

---

## 🎓 Complete Demo Scenario

### Scenario: Demo Password Reset Feature (5 minutes)

1. **Setup** (1 min)
   - Open `demo.html` in browser
   - Server running on port 8000

2. **Generate Blueprint** (1 min)
   - Title: "Password reset via email OTP"
   - Description: Copy from `sample_feature.json[0].description`
   - Criteria: Copy from `sample_feature.json[0].acceptance_criteria`
   - Click "Generate Blueprint"
   - **Result:** 5 test cases generated

3. **Review Tests** (1 min)
   - Reference `sample_test_cases.json[0]`
   - Point out UT vs IT tests
   - Highlight automation hints

4. **Analyze PR** (1 min)
   - Use PR from `sample_pr_diffs.txt` (Password Reset sample)
   - Paste into "Analyze PR" section
   - Use blueprint from Step 2
   - Click "Analyze PR"
   - **Result:** Coverage analysis, risk score

5. **Review Results** (1 min)
   - Show missing tests
   - Show risk score
   - Explain next steps

---

## 🚀 Advanced Usage

### Create Custom Demo Scenarios

1. Mix multiple features
2. Create custom PR diffs
3. Test coverage for complex workflows
4. Demonstrate test prioritization

Example:
- Combine Feature 1 (Password Reset) + Feature 2 (2FA)
- Create PR implementing both
- Show cumulative coverage analysis

---

## 📊 Demo Statistics

When using all samples:
- **Total Features:** 10
- **Total Test Cases:** 25+
- **Total Sample PRs:** 5
- **Total Dependencies:** 52 packages
- **Coverage Scenarios:** 50+

---

## 💾 How to Extend Samples

### Add New Feature:
1. Add to `sample_feature.json`:
   ```json
   {
     "id": "feature-011",
     "title": "Your Feature",
     "description": "...",
     "acceptance_criteria": [...],
     "priority": "high",
     "dependencies": [...]
   }
   ```

2. Add test cases to `sample_test_cases.json`

3. Add PR diff to `sample_pr_diffs.txt`

4. Update `dependencies_config.json`

---

## 🔗 Integration with CI/CD

These samples can be integrated with:
- GitHub Actions
- Jenkins
- GitLab CI
- Azure DevOps

Example GitHub Actions workflow:
```yaml
- name: Generate Blueprint
  run: |
    curl -X POST http://localhost:8000/api/generate-blueprint \
      -H "Content-Type: application/json" \
      -d @samples/sample_feature.json

- name: Analyze PR
  run: |
    curl -X POST http://localhost:8000/api/analyze-pr \
      -H "Content-Type: application/json" \
      -d @samples/pr_analysis.json
```

---

## 📞 Tips for Effective Demos

✅ **Do:**
- Start simple (Feature 1)
- Show real code (PR diffs)
- Explain test types (UT vs IT)
- Point out dependencies
- Discuss risk scores

❌ **Don't:**
- Use too many features at once (pick 2-3)
- Skip the blueprint generation
- Ignore error messages
- Forget to explain the results

---

## 🎉 Success Indicators

Good demo when you can:
✅ Generate blueprint from feature
✅ Show relevant test cases
✅ Analyze sample PR
✅ Explain coverage gaps
✅ Discuss risk assessment
✅ Reference dependencies

---

## 📝 Next Steps

1. Try the samples with demo.html
2. Experiment with Postman collection
3. Create your own features
4. Integrate with your project
5. Share with team

---

**Happy Demoing! 🚀**


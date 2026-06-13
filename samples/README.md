# 📚 Samples Directory Index

**Complete Sample Data Package for AI QA Gatekeeper Demo**

---

## 📁 Quick File Guide

### Core Sample Files

1. **sample_feature.json** (UPDATED)
   - 10 complete feature specifications
   - Each with title, description, acceptance criteria
   - Dependencies listed for each
   - Ready for blueprint generation

2. **sample_test_cases.json** (NEW)
   - 25+ test cases (5 per feature)
   - Test types: UT (Unit), IT (Integration)
   - Priorities: high/medium/low
   - Steps, expected results, automation hints

3. **sample_pr_diffs.txt** (NEW)
   - 5 realistic PR diffs
   - Real Python code snippets
   - Dependency additions
   - Ready for PR analysis

4. **dependencies_config.json** (NEW)
   - 52 total packages
   - Organized by feature
   - Dependency graph
   - Environment configurations

5. **SAMPLES_GUIDE.md** (NEW)
   - Complete usage guide
   - Demo workflows
   -CI/CD integration examples
   - Demo scenarios

6. **integration_example.py** (NEW)
   - Python integration code
   - Load and analyze samples programmatically
   - Report generation
   - Demo scenarios in code

---

## 🎯 Features Included (10 Total)

| ID | Feature | Test Cases | Status |
|----|---------|-----------|--------|
| feature-001 | Password Reset OTP | 5 | ✅ Ready |
| feature-002 | 2FA Authentication | 5 | ✅ Ready |
| feature-003 | User Profiles | 5 | ✅ Ready |
| feature-004 | Session Management | 5 | ✅ Ready |
| feature-005 | RBAC | 5 | ✅ Ready |
| feature-006 | Rate Limiting | - | ✅ Defined |
| feature-007 | Notifications | - | ✅ Defined |
| feature-008 | GDPR/Export | - | ✅ Defined |
| feature-009 | Search/Filter | - | ✅ Defined |
| feature-010 | Audit Logging | - | ✅ Defined |

---

## 🚀 Quick Start

### 1. View Sample Features
```bash
cat sample_feature.json | jq '.[0]'
```

### 2. View Sample Test Cases
```bash
cat sample_test_cases.json | jq '.[0].test_cases'
```

### 3. Generate Blueprint from Sample
```bash
# Using Python
python integration_example.py

# Using curl
curl -X POST http://127.0.0.1:8000/api/generate-blueprint \
  -H "Content-Type: application/json" \
  -d '{"title":"Password reset via email OTP","description":"...","acceptance_criteria":"..."}'
```

### 4. View PR Diffs
```bash
head -50 sample_pr_diffs.txt
```

---

## 📊 File Sizes & Statistics

| File | Size | Lines | Content Type |
|------|------|-------|--------------|
| sample_feature.json | 6.2 KB | 110 | JSON Array |
| sample_test_cases.json | 12.5 KB | 380 | JSON Array |
| sample_pr_diffs.txt | 8.3 KB | 250 | Text/Diffs |
| dependencies_config.json | 7.1 KB | 180 | JSON |
| SAMPLES_GUIDE.md | 12 KB | 380 | Markdown |
| integration_example.py | 8.5 KB | 250 | Python |
| sample_pr_diff.txt | 0.2 KB | 5 | Original |

**Total:** 54.8 KB | 1,555 lines

---

## 🎓 Demo Scenarios

### Scenario 1: Simple Feature (5 min)
- Load Feature 1: Password Reset
- Generate blueprint
- Review test cases
- See risk assessment

**Command:**
```bash
python integration_example.py
# Then run demo_scenario_1()
```

### Scenario 2: Multiple Features (10 min)
- Generate blueprints for all 10 features
- View coverage report
- Identify patterns

**Command:**
```bash
python integration_example.py
# Then run demo_scenario_2()
```

### Scenario 3: PR Analysis (5 min)
- Load blueprint
- Analyze sample PR
- Show coverage gaps
- Discuss risk score

**Command:**
```bash
python integration_example.py
# Then run demo_scenario_3()
```

---

## 🔧 Using with Demo Files

### With demo.html
1. Open `demo.html` in browser
2. In "Generate Blueprint" section:
   - Copy feature from `sample_feature.json`
   - Paste into form
   - Click "Generate Blueprint"
3. In "Analyze PR" section:
   - Copy PR diff from `sample_pr_diffs.txt`
   - Paste into form
   - Click "Analyze PR"

### With Postman
1. Import `AI-QA-Gatekeeper.postman_collection.json`
2. Update request bodies with sample data
3. Send requests
4. Compare results

### With CLI
```bash
# Generate blueprint
curl -X POST http://127.0.0.1:8000/api/generate-blueprint \
  -H "Content-Type: application/json" \
  -d @sample_feature.json

# Analyze PR
curl -X POST http://127.0.0.1:8000/api/analyze-pr \
  -H "Content-Type: application/json" \
  -d '{...}'
```

---

## 👩‍💻 Integration Example Usage

### Run Python Integration Demo
```bash
cd samples/
python integration_example.py
```

### Load Features Programmatically
```python
from integration_example import SampleDataLoader

features = SampleDataLoader.load_features()
test_cases = SampleDataLoader.load_test_cases()
dependencies = SampleDataLoader.load_dependencies()

print(f"Loaded {len(features)} features")
print(f"Loaded {len(test_cases)} test case groups")
```

### Generate Blueprints Programmatically
```python
from integration_example import BlueprintGenerator

generator = BlueprintGenerator()
blueprints = generator.generate_all_blueprints()

for feature_id, result in blueprints.items():
    if result['status'] == 'success':
        print(f"{feature_id}: OK")
```

---

## 📋 What Each File Contains

### sample_feature.json
```
[
  {
    "id": "feature-001",
    "title": "Feature Title",
    "description": "What it does",
    "acceptance_criteria": ["Criteria 1", "Criteria 2"],
    "priority": "high",
    "dependencies": ["dep1", "dep2"]
  },
  ... (10 total features)
]
```

### sample_test_cases.json
```
[
  {
    "feature_id": "feature-001",
    "feature_title": "...",
    "test_cases": [
      {
        "id": "TC-001-001",
        "title": "Test title",
        "type": "UT",
        "priority": "high",
        "steps": [...],
        "expected_result": "...",
        "automation_hint": "..."
      },
      ... (25+ test cases total)
    ]
  }
]
```

### sample_pr_diffs.txt
```
Multiple git diff blocks for:
- Password Reset OTP
- Two-Factor Authentication
- User Profile Management
- Session Management
- RBAC Implementation
```

### dependencies_config.json
```
{
  "core": { packages: [...] },
  "feature-001-password-reset": { packages: [...] },
  ... (10 feature dependency groups)
  "testing": { packages: [...] },
  "development": { packages: [...] }
}
```

---

## ✅ Verification Checklist

- [x] All 10 features defined
- [x] 25+ test cases created (5 per feature)
- [x] PR diffs included for first 5 features
- [x] Dependencies mapped to features
- [x] Python integration example created
- [x] Complete guide written
- [x] All files tested and verified

---

## 🎯 Next Steps

1. **Try the samples:**
   ```bash
   python integration_example.py
   ```

2. **Use with demo:**
   - Open demo.html
   - Copy feature from sample_feature.json
   - Generate blueprint
   - Analyze PR diff from sample_pr_diffs.txt

3. **Create more samples:**
   - Add features 6-10 test cases
   - Add corresponding PRs
   - Update dependencies

4. **Integrate with CI/CD:**
   - Use integration_example.py in pipeline
   - Automate blueprint generation
   - Track coverage over time

---

## 📞 Usage Tips

✅ **For Demos:**
- Start with Feature 1 (Password Reset)
- Show both simple and complex PRs
- Point out test types (UT vs IT)

✅ **For Learning:**
- Read SAMPLES_GUIDE.md first
- Run integration_example.py
- Experiment with different features

✅ **For Integration:**
- Use dependencies_config.json for requirements
- Reference test cases for test planning
- Use sample_pr_diffs.txt for validation

---

**Last Updated:** June 13, 2026  
**Total Samples:** 10 Features, 25+ Test Cases, 5 PRs  
**Status:** ✅ Ready for Production Demo

🚀 Happy Demoing!


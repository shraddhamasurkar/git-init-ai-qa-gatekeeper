# 📬 How to Import Postman Collection - Step By Step

## ✅ API Status
- ✅ `/api/generate-blueprint` - Working ✓
- ✅ `/api/analyze-pr` - Working ✓
- ✅ Postman collection file ready to import

---

## 📖 STEP-BY-STEP IMPORT GUIDE

### Step 1: Open Postman
- Click the Postman icon on your taskbar
- Or search "Postman" in Windows Start menu
- Wait for it to fully load (may take 10-15 seconds)

### Step 2: Click "Import" Button
Look at the **top-left** of Postman:
- You should see buttons like: `File`, `Edit`, `View`, etc.
- Click **"Import"** (appears in the left sidebar or under File menu)
- OR use keyboard shortcut: `Ctrl + O`

### Step 3: Select the Collection File
A file dialog will pop up:
- Navigate to: `C:\REPOs\git init ai-qa-gatekeeper`
- Look for file named: `AI-QA-Gatekeeper.postman_collection.json`
- Click on it to select it
- Click **"Import"** or **"Open"** button

### Step 4: Collection Imported! 🎉
- You should see the collection appear in the **left sidebar**
- It shows: "AI QA Gatekeeper" with folders inside
- Expand it to see the 4 available requests

### Step 5: Send Your First Request
1. Click on **"Generate Blueprint"** in the left sidebar
2. You'll see the request details in the center panel
3. The request body is pre-filled with example data
4. Click the blue **"Send"** button (top-right area)
5. Watch the response appear below! ✨

### Step 6: Try the Analysis Request
1. Expand the "Analyze PR" item in the left sidebar
2. Click on **"Analyze PR"** request
3. Click **"Send"**
4. See the PR analysis results!

---

## 💡 What You Should See After Import

```
AI QA Gatekeeper (Collection)
├── Generate Blueprint
│   └── Full example with real feature
├── Analyze PR
│   └── PR analysis with complete diff
├── Simple Blueprint - Feature Toggle
│   └── Shorter example
└── Simple PR Analysis with minimal diff
    └── Quick demo
```

---

## 🚀 First-Time Tips

### Before You Send Requests:
1. Make sure the uvicorn server is **still running**
   - Check terminal shows: "Application startup complete"
   - If stopped, run: `uvicorn app.main:app --reload --port 8000`

2. Check request URL in Postman
   - Should show: `http://127.0.0.1:8000/api/generate-blueprint`
   - NOT `http://localhost:...` (localhost might not work on your system)

3. Verify method is POST
   - Top-left dropdown should say: `POST`
   - NOT GET, PUT, DELETE, etc.

### After You Send Requests:
1. Look at the **response status** (should be `200 OK`)
2. Response appears in the lower panel
3. Click **"Pretty"** tab to format JSON nicely
4. Click **"Code Snippet"** to see how to call it from code

---

## ⚙️ Modify Requests

### To Change Request Data:
1. Click on the request in sidebar
2. Scroll down to "Body" section
3. Click the **"raw"** tab (should show JSON)
4. Edit the JSON data
5. Click **"Send"** again

### Example: Change the title
```json
{
  "title": "YOUR FEATURE NAME HERE",
  "description": "What does it do?",
  "acceptance_criteria": "What must happen?"
}
```

---

## 🔄 Workflow in Postman

```
1. Generate Blueprint
   ↓ (Copy the response)
   
2. Use that response in Analyze PR request
   ↓ (Replace the "blueprint" field in the PR request)
   
3. Send Analyze PR
   ↓
   See coverage analysis and risk score!
```

---

## 🚨 If Import Fails

### Issue: "File not found after selection"
**Solution:**
1. Copy the file path: `C:\REPOs\git init ai-qa-gatekeeper\AI-QA-Gatekeeper.postman_collection.json`
2. In Postman, go to **File → Import**
3. Paste the path in the "Link" tab instead of selecting a file
4. Click **"Import"**

### Issue: "Invalid collection format"
**Solution:**
1. Close Postman completely
2. Restart it
3. Try import again
4. If still fails, use **demo.html** instead (easier!)

### Issue: "Request returns 404 Not Found"
**Solution:**
1. Check uvicorn is running and shows no errors
2. Verify URL: should be `http://127.0.0.1:8000/api/generate-blueprint`
3. Check method is `POST` (not GET)
4. Try: `http://127.0.0.1:8000/docs` in browser to verify API works

---

## ✨ Advanced Features in Postman

### Save Responses for Later:
1. After sending request
2. Click **"Save Response"** (next to Send button)
3. Name it something descriptive
4. Come back to it anytime

### Create Environment Variables:
1. Click **"Environments"** (top-right)
2. Click **"Create Environment"**
3. Add variable: `base_url` = `http://127.0.0.1:8000`
4. Use in requests as: `{{base_url}}/api/generate-blueprint`

### Share Collection with Team:
1. Right-click collection in sidebar
2. Click **"Share Collection"**
3. Or just share the `.json` file via email/GitHub
4. They can import the same way

---

## 🎯 Next Steps After Successful Import

1. ✅ Try all 4 example requests
2. ✅ Modify the input data and re-send
3. ✅ Copy responses and save them
4. ✅ Test with your own feature requirements
5. ✅ Share collection with QA team
6. ✅ Use in CI/CD automation later

---

## 📞 Troubleshooting Checklist

- [ ] Uvicorn server running on port 8000
- [ ] Postman is open
- [ ] File exists at: `C:\REPOs\git init ai-qa-gatekeeper\AI-QA-Gatekeeper.postman_collection.json`
- [ ] Collection imported successfully (visible in left sidebar)
- [ ] Can see 4 requests in the collection
- [ ] Request method is `POST`
- [ ] Request URL is `http://127.0.0.1:8000/api/generate-blueprint`
- [ ] Response status shows `200 OK`
- [ ] Response contains JSON data

---

## 💡 Alternative If Import Doesn't Work

### Use demo.html Instead (No Postman Needed!)
1. Open `demo.html` in your browser
2. It has a beautiful UI
3. Pre-filled example data
4. Click buttons to test
5. Same results as Postman!

**File Location:** `C:\REPOs\git init ai-qa-gatekeeper\demo.html`

---

## 🎓 Learn More

- **Full Guide:** Read `DEMO_GUIDE.md`
- **Quick Reference:** Read `QUICK_REFERENCE.md`
- **API Docs:** Visit `http://127.0.0.1:8000/docs` in browser
- **Web UI:** Open `demo.html` in browser

---

**Ready? Start at Step 1! 🚀**

If you get stuck, I can help debug. Just let me know what error you see!


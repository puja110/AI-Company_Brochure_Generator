# 🔧 Fix: JSON Error on Generate Button

## Your Error

```
Error: Unexpected token '<', "<!doctype "... is not valid JSON
```

This means your form is sending data to an endpoint that doesn't exist or is returning HTML instead of JSON.

---

## ✅ The Fix (3 Steps)

### Step 1: Replace `app.py`

Use the **"Complete Working Version"** I just created. This has:

- ✅ Correct `/generate` endpoint
- ✅ Proper JSON handling
- ✅ Session management
- ✅ Error handling

### Step 2: Replace `templates/index.html`

Use the **"Fixed Form Submission"** version. This has:

- ✅ Proper data collection
- ✅ Better error handling
- ✅ Remove buttons for extra items
- ✅ Validation

### Step 3: Make sure `templates/brochure.html` exists

Use the **Hybrid Version** from earlier.

---

## 🚀 Quick Test

After replacing files:

```bash
python app.py
```

You should see:

```
🚀 Company Brochure Generator
📝 Generator Form: http://127.0.0.1:5000
👁️  Sample Brochure: http://127.0.0.1:5000/brochure
```

### Test the Sample First:

1. Visit: `http://127.0.0.1:5000/brochure`
2. You should see the sample GreenTech brochure
3. ✅ If this works, your setup is correct!

### Test the Generator:

1. Visit: `http://127.0.0.1:5000`
2. Fill out the form
3. Click "Generate AI-Powered Brochure"
4. Should redirect to your custom brochure

---

## 🐛 Why This Error Happened

The error occurred because:

1. **Missing `/generate` endpoint** - Your form was POSTing to `/generate` but the route didn't exist
2. **Flask returned 404 HTML page** - Instead of JSON, it sent an HTML error page
3. **JavaScript tried to parse HTML as JSON** - This caused the "Unexpected token '<'" error

### The Fix:

The new `app.py` has a proper `/generate` endpoint that:

```python
@app.route("/generate", methods=["POST"])
def generate():
    company_data = request.get_json()  # ← Gets JSON from form
    session['company_data'] = company_data  # ← Stores it
    return jsonify({"success": True})  # ← Returns JSON (not HTML)
```

---

## 📁 Your File Structure Should Be:

```
CompanyBrochure/
├── app.py                      ← NEW: Complete Working Version
├── templates/
│   ├── index.html              ← NEW: Fixed Form Submission
│   └── brochure.html           ← Hybrid Version (from earlier)
└── static/
    └── images/
        └── logo.png            ← Your existing logo
```

---

## 🎯 What Changed

### In `app.py`:

```python
# OLD (your original - didn't have /generate)
@app.route("/")
def brochure():
    return render_template("brochure.html", content=brochure_text)

# NEW (has both routes)
@app.route("/")
def index():
    return render_template("index.html")  # ← Form

@app.route("/generate", methods=["POST"])
def generate():
    company_data = request.get_json()
    session['company_data'] = company_data
    return jsonify({"success": True})  # ← Returns JSON!

@app.route("/brochure")
def brochure():
    return render_template("brochure.html", company_data=data)
```

### In `index.html`:

```javascript
// Better error handling
const response = await fetch("/generate", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(companyData),
});

// Check if response is JSON
const contentType = response.headers.get("content-type");
if (!contentType || !contentType.includes("application/json")) {
  throw new Error("Server returned non-JSON response");
}

const result = await response.json();
```

---

## ✅ Verification Steps

After updating files, test each step:

### 1. Flask Starts Without Errors

```bash
python app.py
# Should show:
# 🚀 Company Brochure Generator
# No errors!
```

### 2. Sample Brochure Works

```
Visit: http://127.0.0.1:5000/brochure
Should show: GreenTech Solutions brochure
```

### 3. Form Loads

```
Visit: http://127.0.0.1:5000
Should show: Purple gradient form
```

### 4. Form Submits

```
Fill form → Click Generate
Should: Redirect to brochure with YOUR data
```

---

## 🆘 If Still Getting Errors

### Check Flask Console

Look for error messages when you click Generate. They'll tell you exactly what's wrong.

### Check Browser Console

1. Press F12
2. Go to Console tab
3. Look for errors
4. Check Network tab to see what the server returned

### Test the Endpoint Manually

In a new terminal:

```bash
curl -X POST http://127.0.0.1:5000/generate \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","tagline":"Test"}'
```

Should return:

```json
{ "success": false, "error": "Missing required field: mission" }
```

This confirms the endpoint works!

---

## 🎯 Summary

**The Problem:** Form was sending JSON to a non-existent endpoint
**The Solution:** Add proper `/generate` endpoint that returns JSON
**The Result:** Form now works perfectly!

Just replace those 2 files (`app.py` and `templates/index.html`) and you're good to go! 🚀

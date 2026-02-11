# 🚀 QUICK DEPLOYMENT GUIDE - RENDER.COM

Follow these simple steps to deploy your API in 10 minutes!

## ✅ CHECKLIST BEFORE STARTING

- [ ] GitHub account created
- [ ] All API files downloaded
- [ ] Internet connection stable

---

## 📝 STEP-BY-STEP DEPLOYMENT

### STEP 1: Upload to GitHub (5 minutes)

**Option A: Using GitHub Website (Easiest - No Git Install Needed)**

1. Go to https://github.com
2. Click "Sign up" (or "Sign in" if you have account)
3. After login, click the "+" icon (top right) → "New repository"
4. Fill in:
   - Repository name: `forest-fire-api`
   - Description: "AI Forest Fire Detection API"
   - Public or Private: Choose "Public"
   - ✅ Check "Add a README file"
5. Click "Create repository"
6. Click "Add file" → "Upload files"
7. Drag and drop ALL your files:
   - app.py
   - requirements.txt
   - README.md
   - .gitignore
   - Procfile
   - seed_data.py
8. Scroll down, click "Commit changes"

✅ Your code is now on GitHub!

---

**Option B: Using Git Command Line (For Advanced Users)**

```bash
# 1. Install Git from: https://git-scm.com/downloads

# 2. Configure Git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 3. Navigate to your project folder
cd path/to/forest-fire-api

# 4. Initialize Git
git init

# 5. Add all files
git add .

# 6. Commit
git commit -m "Initial commit - Forest Fire API"

# 7. Create repo on GitHub.com, then connect it
git remote add origin https://github.com/YOUR_USERNAME/forest-fire-api.git
git branch -M main
git push -u origin main
```

---

### STEP 2: Deploy on Render (5 minutes)

1. **Go to https://render.com**

2. **Sign Up/Login**
   - Click "Get Started"
   - Choose "Sign up with GitHub" (easiest option)
   - Authorize Render to access GitHub

3. **Create New Web Service**
   - Click "New +" button (top right)
   - Select "Web Service"

4. **Connect Repository**
   - You'll see your GitHub repositories
   - Find and click "forest-fire-api"
   - Click "Connect"

5. **Configure Service**
   Fill in the form:
   
   ```
   Name: forest-fire-api
   (or any name you like - this will be in your URL)
   
   Environment: Python 3
   
   Region: Choose closest to you (e.g., Singapore for India)
   
   Branch: main
   
   Build Command: pip install -r requirements.txt
   
   Start Command: gunicorn --worker-class eventlet -w 1 app:app
   
   Instance Type: Free
   ```

6. **Advanced Settings** (Optional - Can Skip)
   - Click "Advanced"
   - Add environment variable if needed:
     - Key: `PYTHON_VERSION`
     - Value: `3.11.0`

7. **Create Web Service**
   - Scroll down
   - Click "Create Web Service"

8. **Wait for Deployment** (2-5 minutes)
   - You'll see logs appearing
   - Wait for "Build successful" message
   - Then wait for "Your service is live"

✅ Your API is now live!

---

### STEP 3: Get Your API URL

After deployment completes:

1. You'll see a URL at the top like:
   ```
   https://forest-fire-api-xxxx.onrender.com
   ```

2. Copy this URL

3. Test it in browser:
   ```
   https://forest-fire-api-xxxx.onrender.com/api/health
   ```

You should see:
```json
{
  "status": "healthy",
  "timestamp": "2024-02-11T...",
  "version": "1.0.0"
}
```

✅ API is working!

---

### STEP 4: Connect to Your Frontend

Update your web app code:

```javascript
// Find this line in your app:
const API_URL = 'http://localhost:5000';

// Change it to your Render URL:
const API_URL = 'https://forest-fire-api-xxxx.onrender.com';
```

Save and refresh your web app - it should now connect to your live API!

---

## 🧪 TESTING YOUR API

### Test in Browser

Open these URLs in your browser:

```
https://your-url.onrender.com/
https://your-url.onrender.com/api/health
https://your-url.onrender.com/api/drone/status
https://your-url.onrender.com/api/weather
https://your-url.onrender.com/api/detections/live
```

### Test with cURL (Command Line)

```bash
curl https://your-url.onrender.com/api/drone/status
curl https://your-url.onrender.com/api/weather
```

---

## ⚠️ IMPORTANT NOTES

### Free Tier Limitations

✅ **Pros:**
- Completely free
- No credit card required
- SSL certificate included
- Custom domain support

⚠️ **Cons:**
- Sleeps after 15 minutes of inactivity
- Takes 30-60 seconds to wake up on first request
- Limited to 750 hours/month

### Before Your Presentation

**IMPORTANT:** Wake up your API before demo!

1. Open the URL 5 minutes before presentation
2. Make a few test requests
3. It will stay awake during your demo

Or use UptimeRobot (free):
- Go to https://uptimerobot.com
- Add your API URL
- It will ping every 5 minutes (keeps it awake)

---

## 🔧 TROUBLESHOOTING

### Problem: Build Failed
**Solution:** 
- Check your requirements.txt file
- Make sure all files are uploaded
- Check Render logs for errors

### Problem: API Responds Slow
**Reason:** Free tier slept, waking up
**Solution:** Wait 30 seconds on first request

### Problem: CORS Error in Frontend
**Solution:**
- Make sure you're using the correct URL
- Check that URL has https:// (not http://)
- Verify CORS is enabled in app.py (it is by default)

### Problem: Can't See My Repo on Render
**Solution:**
- Make sure you authorized Render to access GitHub
- Refresh the page
- Try disconnecting and reconnecting GitHub

---

## 🔄 UPDATING YOUR API

When you make changes:

1. **Update code on GitHub:**
   - Go to your repo on GitHub.com
   - Click on the file you want to edit
   - Click pencil icon (Edit)
   - Make changes
   - Click "Commit changes"

2. **Render auto-deploys:**
   - Render automatically detects changes
   - Rebuilds and redeploys (takes 2-3 minutes)
   - You'll see progress in Render dashboard

---

## 📊 MONITORING YOUR API

### Render Dashboard

View your service at: https://dashboard.render.com

You can see:
- Service status (Running/Sleeping)
- Logs (real-time)
- Deployment history
- Resource usage

### Check Logs

1. Go to Render dashboard
2. Click your service
3. Click "Logs" tab
4. See real-time API logs

---

## 🎉 SUCCESS CHECKLIST

- [ ] Code uploaded to GitHub
- [ ] Render service created
- [ ] Build completed successfully
- [ ] API health check returns success
- [ ] Frontend connected to API
- [ ] All endpoints tested
- [ ] Presentation ready!

---

## 📞 NEED HELP?

Common issues:
1. **Forgot to add file?** Upload it on GitHub, Render will auto-redeploy
2. **Wrong Python version?** Add PYTHON_VERSION=3.11.0 in environment variables
3. **Service keeps failing?** Check logs in Render dashboard

---

## 🎓 FOR YOUR PROJECT REPORT

### API URL to Include:
```
Production API: https://your-app.onrender.com
Documentation: https://your-app.onrender.com/
```

### Screenshots to Take:
1. Render dashboard showing service running
2. API health check response
3. Drone status endpoint response
4. Detection history response
5. GitHub repository

### Technologies to Mention:
- Backend: Python Flask
- Database: SQLite
- Real-time: Socket.IO
- Deployment: Render.com
- Version Control: Git/GitHub
- Server: Gunicorn + Eventlet

---

**🎉 That's it! Your API is now live and ready for your project!**

Total time: ~10 minutes ⏱️
Cost: $0 (FREE!) 💰

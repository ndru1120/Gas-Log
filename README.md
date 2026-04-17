# ⛽ Fuel Log PWA — Setup Guide

A mobile-first fuel tracking app that installs on your Home Screen and backs up to Google Drive.

---

## 📱 What You Get
- Install on iPhone/Android Home Screen (works like a real app)
- Log fill-ups at the pump in seconds
- MPG, cost, and gas price charts
- **Auto-backup to Google Drive** (silent, every fill-up)
- Anyone can use the same URL with their own car

---

## 🚀 Step 1: Deploy to GitHub Pages (Free, ~5 min)

### A. Create a GitHub account
Go to [github.com](https://github.com) and sign up (free).

### B. Create a new repository
1. Click the **+** button → **New repository**
2. Name it: `fuel-log` (or anything you like)
3. Set to **Public**
4. Click **Create repository**

### C. Upload the files
1. Click **uploading an existing file**
2. Drag ALL files from this folder into the upload area:
   - `index.html`
   - `manifest.json`
   - `sw.js`
   - `icons/` folder (both PNG files)
3. Click **Commit changes**

### D. Enable GitHub Pages
1. Go to **Settings** → **Pages** (left sidebar)
2. Under **Source**, select **Deploy from a branch**
3. Choose **main** branch, **/ (root)** folder
4. Click **Save**

Your app will be live at:
`https://YOUR-USERNAME.github.io/fuel-log`

(Takes ~1 minute to go live)

---

## ☁️ Step 2: Set Up Google Drive Backup (Optional but recommended)

### A. Create a Google Cloud project
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Click **Select a project** → **New Project**
3. Name it `Fuel Log`, click **Create**

### B. Enable the Drive API
1. Go to **APIs & Services** → **Library**
2. Search for **Google Drive API**
3. Click **Enable**

### C. Create OAuth credentials
1. Go to **APIs & Services** → **Credentials**
2. Click **+ Create Credentials** → **OAuth client ID**
3. If prompted, configure the **OAuth consent screen** first:
   - User Type: **External**
   - App name: `Fuel Log`
   - Add your email as test user
   - Save
4. Back to **Create OAuth client ID**:
   - Application type: **Web application**
   - Name: `Fuel Log`
   - Authorized JavaScript origins: `https://YOUR-USERNAME.github.io`
   - Authorized redirect URIs: `https://YOUR-USERNAME.github.io/fuel-log/`
5. Click **Create** — copy the **Client ID**

### D. Add your Client ID to the app
1. Open `index.html` in a text editor
2. Find this line (near the top of the `<script>` section):
   ```
   const GOOGLE_CLIENT_ID = 'YOUR_GOOGLE_CLIENT_ID_HERE';
   ```
3. Replace `YOUR_GOOGLE_CLIENT_ID_HERE` with your actual Client ID
4. Save and re-upload to GitHub

---

## 📲 Step 3: Add to Home Screen

### iPhone (Safari)
1. Open your GitHub Pages URL in **Safari**
2. Tap the **Share** button (box with arrow, bottom of screen)
3. Scroll down → tap **Add to Home Screen**
4. Name it **Fuel Log** → tap **Add**

### Android (Chrome)
1. Open your GitHub Pages URL in **Chrome**
2. Tap the **three-dot menu** (top right)
3. Tap **Add to Home screen**
4. Tap **Add**

---

## 🔄 How Updates Work

When you want to update the app:
1. I make changes and give you new files
2. You drag-and-drop the updated files to your GitHub repo
3. GitHub Pages rebuilds automatically (~1 min)
4. Your Home Screen app gets the update next time it loads

---

## 📤 Sharing with Others

Just send them your GitHub Pages URL:
`https://YOUR-USERNAME.github.io/fuel-log`

When they open it, they set up **their own car** — completely separate from yours. Each person's data stays on **their own device** (and their own Google Drive if they connect it).

---

## ❓ Troubleshooting

**App not updating after changes?**
Hard-refresh in Safari: tap the Share button → tap the URL bar → pull down to refresh.

**Drive backup not working?**
The OAuth token expires after 1 hour of inactivity. Just tap the ☁ icon to reconnect.

**Lost data after clearing browser?**
That's why Drive backup is important! Connect Drive and your data will restore automatically.

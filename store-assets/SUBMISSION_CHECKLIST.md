# Chrome Web Store Submission Checklist

Use this checklist to ensure you have everything ready before submitting.

## ✅ Pre-Submission Checklist

### Files Ready
- [x] **Production ZIP created** - `dentsu-kantine-extension.zip` (in parent folder)
- [x] **Small promo tile** - `promo-images/small-promo-tile-440x280.png`
- [x] **Marquee tile** - `promo-images/marquee-tile-1400x560.png`
- [ ] **Screenshots added** - Add 1-5 screenshots to `screenshots/` folder
  - Recommended: 1280x800px PNG
  - Minimum 1, maximum 5
  - Show the extension in action

### Documentation
- [x] **Store listing text** - `STORE_LISTING.md` completed
- [x] **Privacy policy** - `PRIVACY_POLICY.md` created
- [x] **Permission justifications** - `PERMISSION_JUSTIFICATIONS.md` ready
- [ ] **Privacy policy hosted** - Upload to GitHub Pages/website and get URL
- [ ] **Contact email added** - Update in `STORE_LISTING.md`

### Account Setup
- [x] **Chrome Web Store developer account** - You have one
- [x] **$5 registration fee paid** - Already done

## 📋 Submission Steps

### Step 1: Prepare Final Materials

- [ ] Add your screenshot(s) to `screenshots/` folder
- [ ] Host `PRIVACY_POLICY.md` on an accessible URL:
  - Option A: GitHub Pages (recommended)
  - Option B: Company website
  - Option C: Google Docs (share publicly)
- [ ] Update support email in `STORE_LISTING.md`
- [ ] Review all text in `STORE_LISTING.md` for accuracy

### Step 2: Access Developer Dashboard

- [ ] Go to: https://chrome.google.com/webstore/devconsole
- [ ] Sign in with your Google account
- [ ] Click **"New Item"** button

### Step 3: Upload Package

- [ ] Click "Choose file"
- [ ] Upload: `dentsu-kantine-extension.zip` (from parent folder)
- [ ] Wait for upload to complete
- [ ] Review any warnings/errors

### Step 4: Store Listing Tab

#### Item Details
- [ ] **Extension name:** Dentsu Kantine Menu
- [ ] **Summary:** (Copy short description from `STORE_LISTING.md`)
  ```
  Quick view of the daily lunch menu from Dentsu Kantine without the clutter of ordering options.
  ```

#### Detailed Description
- [ ] Copy full description from `STORE_LISTING.md`
- [ ] Review formatting (Chrome Web Store supports markdown-like formatting)

#### Category
- [ ] Select: **Productivity**

#### Language
- [ ] Primary: **English**

### Step 5: Graphics Tab

#### Extension Icon
- [ ] Auto-detected from manifest (128x128) - No action needed ✓

#### Screenshots
- [ ] Upload screenshot 1 (required)
- [ ] Upload screenshot 2 (optional)
- [ ] Upload screenshot 3 (optional)
- [ ] Upload screenshot 4 (optional)
- [ ] Upload screenshot 5 (optional)

#### Promotional Images
- [ ] **Small tile (required):** Upload `promo-images/small-promo-tile-440x280.png`
- [ ] **Marquee tile (optional):** Upload `promo-images/marquee-tile-1400x560.png`

### Step 6: Privacy Tab

#### Privacy Policy
- [ ] **Privacy policy URL:** Enter the URL where you hosted `PRIVACY_POLICY.md`

#### Data Usage
- [ ] Select: "No, this item does not collect user data"
- [ ] (This is accurate - we don't collect any user data)

#### Permissions
- [ ] **activeTab:**
  - Justification: Copy from `PERMISSION_JUSTIFICATIONS.md` section 1
  ```
  Required to display the extension popup interface when users click the extension icon.
  This is standard for popup-based extensions.
  ```

- [ ] **Host: dentsukantine.com:**
  - Justification: Copy from `PERMISSION_JUSTIFICATIONS.md` section 2
  ```
  Reference to the official Dentsu Kantine website for CORS compatibility.
  Ensures seamless integration with Dentsu infrastructure.
  ```

- [ ] **Host: app-dentsu-kitchen-prd-be.azurewebsites.net:**
  - Justification: Copy from `PERMISSION_JUSTIFICATIONS.md` section 3
  ```
  Required to fetch daily menu data from the official Dentsu Kantine API endpoint.
  Makes a single GET request to retrieve menu information (dish names, descriptions, prices).
  This is the core functionality of the extension. No user data is sent to the API.
  ```

### Step 7: Distribution Tab

#### Visibility
- [ ] Select distribution type:
  - **Public** - Anyone can find and install (default)
  - **Unlisted** - Only people with link (recommended for internal tool)
  - **Private** - Only your organization

  **Recommendation:** Consider "Unlisted" since this is an internal Dentsu tool that requires company network access.

#### Countries
- [ ] **All countries** OR
- [ ] **Select specific countries** (e.g., Denmark if Dentsu Kantine is Denmark-only)

### Step 8: Review and Submit

- [ ] Review all tabs for completeness
- [ ] Check for any red error indicators
- [ ] Review the preview of your listing
- [ ] Click **"Submit for Review"**

## 📝 Expected Timeline

- **Initial Review:** 24-48 hours typically
- **Status:** Check dashboard for updates
- **Email:** Google will email you about review status

## ⚠️ Potential Review Questions

Be prepared to answer:

1. **"What is the purpose of the host permissions?"**
   - Answer with content from `PERMISSION_JUSTIFICATIONS.md`

2. **"Why do you need access to azurewebsites.net domain?"**
   - "This is the official Dentsu Kantine API endpoint that provides menu data. It's the same API the website uses."

3. **"Does this extension require authentication?"**
   - "No, but it does require network access to the Dentsu infrastructure (company network/VPN)."

4. **"How do users get access?"**
   - "This is available to Dentsu employees and requires connection to the company network to access the API."

## ✉️ After Submission

- [ ] Save the extension ID (you'll get this after first submission)
- [ ] Monitor your email for review updates
- [ ] Check dashboard regularly for status changes
- [ ] Respond promptly to any review questions

## 🎯 Post-Approval

- [ ] Test the published extension
- [ ] Share the Chrome Web Store link with Dentsu colleagues
- [ ] Monitor reviews/ratings
- [ ] Update extension as needed (API changes, bugs, features)

## 📞 Support Resources

- **Chrome Web Store Help:** https://support.google.com/chrome_webstore
- **Developer Program Policies:** https://developer.chrome.com/docs/webstore/program-policies
- **Publishing Guide:** https://developer.chrome.com/docs/webstore/publish

---

## Quick Reference URLs

- **Developer Dashboard:** https://chrome.google.com/webstore/devconsole
- **Publishing Docs:** https://developer.chrome.com/docs/webstore/publish
- **Image Requirements:** https://developer.chrome.com/docs/webstore/images

---

**Good luck with your submission! 🚀**

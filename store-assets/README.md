# Chrome Web Store Submission Assets

This folder contains all materials needed for submitting the Dentsu Kantine Menu extension to the Chrome Web Store.

## 📁 Folder Structure

```
store-assets/
├── promo-images/
│   ├── small-promo-tile-440x280.png      (Required)
│   └── marquee-tile-1400x560.png         (Optional, for featuring)
├── screenshots/
│   └── [Add your screenshots here]       (1280x800 or 640x400, min 1, max 5)
├── STORE_LISTING.md                      (Store description copy)
├── PRIVACY_POLICY.md                     (Privacy policy text)
├── PERMISSION_JUSTIFICATIONS.md          (For review process)
├── generate_promo_images.py              (Script to regenerate promo images)
└── README.md                             (This file)
```

## ✅ Completed Assets

### Promotional Images
- ✅ **Small Promo Tile** (440x280px) - `promo-images/small-promo-tile-440x280.png`
  - Purple gradient background with fork/spoon icon
  - Extension name and tagline
  - Ready to upload

- ✅ **Marquee Tile** (1400x560px) - `promo-images/marquee-tile-1400x560.png`
  - Large format promotional image
  - Features list included
  - Optional but recommended

### Documentation
- ✅ **Store Listing** - `STORE_LISTING.md`
  - Short description (132 chars)
  - Detailed description (full copy)
  - Category: Productivity
  - Keywords/tags

- ✅ **Privacy Policy** - `PRIVACY_POLICY.md`
  - Complete privacy policy text
  - GDPR/CCPA compliant
  - Ready to host on GitHub Pages or website

- ✅ **Permission Justifications** - `PERMISSION_JUSTIFICATIONS.md`
  - Detailed explanation of each permission
  - Data flow diagrams
  - Security measures
  - For Chrome Web Store review team

## 📸 Todo: Screenshots

**You need to add:** 1-5 screenshots of the extension in action

### Screenshot Requirements:
- **Size:** 1280x800px (recommended) or 640x400px
- **Format:** PNG or JPEG
- **Quantity:** Minimum 1, maximum 5
- **Content:** Show the extension popup with the menu displayed

### How to Create Screenshots:

1. **Open the extension** in Chrome
2. **Click the extension icon** to open the popup
3. Take a screenshot showing the menu
4. **Crop/resize to 1280x800px**
5. Save to `store-assets/screenshots/`

### Screenshot Ideas:
1. Main popup showing full menu
2. Loading state (if you can capture it)
3. Different menu items/categories
4. Extension icon in toolbar (optional)
5. Error state with retry button (optional)

## 🚀 Submission Checklist

### Before Submitting:

- [x] Production ZIP created (`dentsu-kantine-extension.zip`)
- [x] Small promo tile (440x280px) generated
- [x] Marquee tile (1400x560px) generated
- [ ] **Add 1-5 screenshots to screenshots/ folder**
- [ ] Host privacy policy on accessible URL
- [ ] Update contact email in STORE_LISTING.md
- [ ] Review all copy for accuracy

### During Submission:

1. **Upload ZIP**
   - File: `dentsu-kantine-extension.zip` (in parent folder)

2. **Store Listing**
   - Copy text from `STORE_LISTING.md`
   - Short description (under 132 chars)
   - Detailed description (full text)
   - Category: Productivity

3. **Graphics**
   - Upload: `promo-images/small-promo-tile-440x280.png`
   - Upload: All screenshots from `screenshots/`
   - Optional: `promo-images/marquee-tile-1400x560.png`

4. **Privacy**
   - Enter privacy policy URL
   - Copy permission justifications from `PERMISSION_JUSTIFICATIONS.md`

5. **Distribution**
   - Select: Public
   - Countries: All or specify

## 📝 Notes for Submission

### Important Considerations:

1. **Network Requirements**
   - Extension requires Dentsu network/VPN access
   - Consider mentioning this in the description
   - May want to use "Unlisted" distribution instead of "Public"

2. **Internal Use**
   - This is primarily an internal tool for Dentsu employees
   - Public distribution may not be ideal
   - "Unlisted" allows sharing via link without public listing

3. **API Access**
   - Extension accesses internal Dentsu API
   - Make this clear in permission justifications
   - Reviewers need to understand it's for authorized use

### Review Process:

- **Timeline:** Usually 24-48 hours
- **May request:** Additional clarification on permissions
- **Be prepared to:** Explain the internal API access
- **Response:** Have PERMISSION_JUSTIFICATIONS.md ready

## 🔄 Regenerating Promotional Images

If you need to update the promotional images:

```bash
cd store-assets
python3 generate_promo_images.py
```

This will regenerate:
- `promo-images/small-promo-tile-440x280.png`
- `promo-images/marquee-tile-1400x560.png`

## 📧 Contact Information

Before submitting, update these fields in `STORE_LISTING.md`:
- [ ] Support Email
- [ ] Privacy Policy URL (after hosting PRIVACY_POLICY.md)

## 🔗 Hosting Privacy Policy

**Option 1: GitHub Pages**
1. Create a new GitHub repository or use existing
2. Upload PRIVACY_POLICY.md
3. Enable GitHub Pages in repository settings
4. Use the generated URL in your submission

**Option 2: Company Website**
1. Upload PRIVACY_POLICY.md to your website
2. Make it publicly accessible
3. Use that URL in your submission

**Option 3: Google Docs**
1. Create a Google Doc with the privacy policy text
2. Set sharing to "Anyone with the link"
3. Use the shared link (not ideal, but acceptable)

## ✨ Next Steps

1. **Add your screenshots** to the `screenshots/` folder
2. **Host the privacy policy** and get the URL
3. **Update contact information** in STORE_LISTING.md
4. **Go to Chrome Web Store Developer Dashboard:**
   - https://chrome.google.com/webstore/devconsole
5. **Click "New Item"** and follow the submission process
6. **Upload the ZIP** from the parent folder
7. **Use the materials** in this folder for the listing

Good luck with your submission! 🚀

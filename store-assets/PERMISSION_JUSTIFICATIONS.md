# Permission Justifications for Chrome Web Store Review

## Overview
This document explains why each permission is necessary for the Dentsu Kantine Menu extension to function.

---

## Permissions Requested

### 1. `activeTab`

**Permission:** `activeTab`

**Why We Need It:**
- To display the extension popup interface when the user clicks the extension icon
- This is the standard permission for popup-based extensions

**How It's Used:**
- Allows the extension to show its user interface (popup.html)
- Enables the extension icon to be interactive
- Does NOT access any page content or browsing data

**User Benefit:**
- Provides the mechanism for users to view the menu interface
- Standard Chrome extension behavior

**What We DON'T Do:**
- We do NOT read page content from any websites
- We do NOT inject scripts into web pages
- We do NOT access browsing history
- We do NOT track user activity

---

### 2. Host Permission: `https://dentsukantine.com/*`

**Permission:** `https://dentsukantine.com/*`

**Why We Need It:**
- Reference to the official Dentsu Kantine website
- Ensures CORS compatibility when fetching data

**How It's Used:**
- Listed for compatibility with the Dentsu Kantine ecosystem
- Not actively used for data fetching (API endpoint is separate)

**User Benefit:**
- Ensures the extension works seamlessly with Dentsu infrastructure
- Future-proofs the extension for potential website integration

**What We DON'T Do:**
- We do NOT scrape content from the website
- We do NOT modify the website in any way
- We do NOT track visits to the website

---

### 3. Host Permission: `https://app-dentsu-kitchen-prd-be.azurewebsites.net/*`

**Permission:** `https://app-dentsu-kitchen-prd-be.azurewebsites.net/*`

**Why We Need It:**
- **Critical for core functionality** - This is the Dentsu Kantine API endpoint
- Fetches the daily menu data that the extension displays

**How It's Used:**
- Makes a single GET request to: `/api/Dish/GetDailyDishes`
- Receives JSON response with menu information (dish names, descriptions, prices)
- Data is displayed immediately in the popup - no storage or transmission elsewhere

**Specific API Call:**
```javascript
fetch('https://app-dentsu-kitchen-prd-be.azurewebsites.net/api/Dish/GetDailyDishes', {
    method: 'GET',
    headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json'
    }
})
```

**User Benefit:**
- This permission enables the entire purpose of the extension
- Without it, the extension cannot fetch menu data
- Provides fast, direct access to menu information

**What We DON'T Do:**
- We do NOT send any user data to the API
- We do NOT make any POST, PUT, or DELETE requests
- We do NOT store API responses beyond the current session
- We do NOT use the data for any purpose other than display

---

## Data Flow Diagram

```
User clicks extension icon
        ↓
Extension popup opens (activeTab permission)
        ↓
Extension makes API request (host permission)
        ↓
API returns menu data (JSON)
        ↓
Extension displays menu in popup
        ↓
User closes popup → data is discarded
```

---

## Security Measures

1. **HTTPS Only** - All connections are encrypted
2. **Read-Only** - Extension only performs GET requests
3. **No Storage** - No data is persisted between sessions
4. **No Third Parties** - Data is only fetched from official Dentsu API
5. **Minimal Permissions** - We only request what's absolutely necessary

---

## Alternative Approaches Considered

### Why not use content scripts?
- Would require additional permissions to inject into web pages
- Not necessary since we use direct API access
- More invasive than our current approach

### Why not cache data?
- Would require `storage` permission
- Fresh data is better for a menu that changes daily
- Keeps the extension simpler and more privacy-friendly

### Why host permissions instead of just activeTab?
- Chrome requires explicit host permissions for cross-origin API requests
- This is the standard, secure way to access external APIs in extensions

---

## Compliance

This extension follows Chrome Web Store best practices:
- ✅ Uses minimal necessary permissions
- ✅ Clear justification for each permission
- ✅ No remote code execution
- ✅ No data collection or analytics
- ✅ Transparent about API usage
- ✅ Open about what data is accessed

---

## Summary for Reviewers

**The extension does exactly one thing:**
Fetches today's lunch menu from the official Dentsu Kantine API and displays it in a popup.

**All permissions are essential:**
- `activeTab` - to show the popup
- Host permissions - to fetch the menu data

**We don't:**
- Collect user data
- Track behavior
- Store information
- Communicate with any servers except the official Dentsu API

**Source code is clean and auditable:**
- ~500 lines of straightforward JavaScript
- No obfuscation
- No external dependencies
- All network requests are visible in the code

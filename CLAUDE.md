# Dentsu Kantine Extension - Project Documentation

## Project Overview

A Chrome browser extension that provides quick access to the daily menu from dentsukantine.com. The extension displays the menu in a clean popup interface without ordering functionality.

**Status:** ✅ Working and tested
**Version:** 1.0.1
**Approach:** API-based (direct JSON fetch from backend)

## Architecture

### Core Components

1. **manifest.json** - Chrome Extension configuration (Manifest V3)
   - Defines host permissions for dentsukantine.com and Azure API backend
   - Configures popup action with fork & spoon icons
   - Uses minimal required permissions for security
   - Future-proof with Manifest V3 specification

2. **popup.html** - User interface structure
   - Simple layout with header, loading state, error state, and menu display
   - Semantic HTML for accessibility
   - Mobile-responsive design

3. **popup.js** - Business logic
   - Fetches menu data directly from the Dentsu Kantine API
   - Parses JSON response and displays menu items
   - Handles various API response formats intelligently
   - Error handling with retry capability

4. **styles.css** - Visual design
   - Modern, clean aesthetic with purple gradient header (#667eea → #764ba2)
   - Loading spinner animation
   - Responsive layout for different popup sizes (400px width)
   - Category badges and price styling
   - Consistent 8px spacing system

5. **icons/** - Extension branding
   - Generated fork and spoon icon at 16px, 48px, and 128px
   - Python script for regenerating icons if needed

## Technical Decisions

### Why Manifest V3?
- Future-proof (V2 is being deprecated)
- Better security model
- Required for new Chrome extensions

### Why vanilla JavaScript?
- No build step required
- Faster load times
- Simpler deployment and debugging
- No external dependencies to maintain

### Why API-based approach?
- More reliable than HTML scraping
- Faster (JSON vs HTML parsing)
- Not affected by website UI changes
- Uses the same data source as the website itself

## Configuration

The extension uses a simple configuration in `popup.js`:

```javascript
const CONFIG = {
    apiUrl: 'https://app-dentsu-kitchen-prd-be.azurewebsites.net/api/Dish/GetDailyDishes'
};
```

The API endpoint is the same one used by the dentsukantine.com website, discovered via browser DevTools Network tab.

### API Response Format

The extension intelligently handles multiple response formats:
- Direct arrays: `[{dish}, {dish}]`
- Wrapped responses: `{data: [...]}` or `{dishes: [...]}`
- Field name variations: `name`/`Name`, `description`/`Description`, etc.

**Actual Response Structure (tested):**
The GetDailyDishes endpoint returns a JSON array of dish objects. Each dish object contains fields like name, description, category, and price. The extension flexibly extracts these fields regardless of casing.

**Data Displayed:**
- Dish name (required)
- Description/ingredients (optional)
- Category badge (optional, styled in purple)
- Price in DKK (optional, styled in purple)

## Development Workflow

### Initial Setup
```bash
cd /Users/Erik.kiebe/code/dentsu-kantine-extention
# Load as unpacked extension in chrome://extensions
```

### Making Changes
1. Edit source files (popup.js, styles.css, etc.)
2. Go to chrome://extensions/
3. Click reload icon on the extension card
4. Test changes by clicking the extension icon

### Regenerating Icons
```bash
cd icons
python3 generate_icons.py
```

## Known Limitations

1. **API Dependency**
   - Extension depends on the Dentsu Kantine API
   - May break if API endpoint changes
   - Requires network access to Dentsu infrastructure

2. **No Offline Support**
   - Requires active connection to dentsukantine.com
   - Menu fetched fresh each time
   - Could add caching if needed

3. **Network Access**
   - Likely requires VPN or being on Dentsu network
   - CORS handled via host_permissions in manifest
   - API must be accessible from user's location

## Future Enhancements

### Possible Improvements
- Add caching for offline viewing
- Implement automatic refresh on menu update
- Add settings page for custom selectors
- Support for weekly menu view
- Notifications for new menu items

### Not Recommended
- ❌ Ordering functionality (defeats the purpose)
- ❌ External analytics (privacy concern)
- ❌ Complex frameworks (unnecessary overhead)

## Troubleshooting Guide

### Extension Won't Load
- Verify all files present
- Check manifest.json syntax
- Enable Developer Mode in Chrome

### Menu Not Displaying
1. Right-click extension icon → Inspect popup
2. Check Console tab for errors
3. Look for API fetch errors
4. Verify API endpoint is accessible (try URL in browser)
5. Ensure you're on Dentsu network/VPN
6. Check Network tab for CORS issues

### Icons Not Showing
- Verify icon files exist in icons/ folder
- Check file permissions
- Ensure filenames match manifest.json

## Project Philosophy

This project follows the KISS principle (Keep It Simple, Stupid):

- No unnecessary frameworks
- Minimal dependencies (zero external libraries)
- Clear, readable code
- Pragmatic error handling
- Focus on core functionality

The extension does one thing well: show the menu quickly and clearly.

## Implementation Journey

### Initial Approach (v0.1)
- Started with HTML scraping strategy
- Multiple fallback selectors for different page structures
- Proved unreliable due to JavaScript-rendered content

### Final Approach (v1.0) ✅
- Discovered API endpoint via browser DevTools Network tab
- Switched to direct API calls
- Much more reliable and faster
- No dependency on UI structure
- Uses same data source as the website

### Key Learnings
1. **Always check Network tab first** - APIs are more reliable than scraping
2. **Flexible field parsing** - Handle both camelCase and PascalCase
3. **Console logging** - Essential for debugging extension issues
4. **Manifest V3** - Required for modern Chrome extensions
5. **Simple is better** - Vanilla JS is sufficient for small extensions

### Chrome Web Store Compliance (v1.0.1)
**Issue:** Initial submission rejected due to excessive permissions (Violation: Purple Potassium)
- Extension requested `activeTab` permission but didn't use it
- Chrome Web Store policy requires only necessary permissions

**Resolution:**
- Removed unused `activeTab` permission from manifest.json
- Extension only needs `host_permissions` for API fetch requests
- No functionality changes required

**Policy Reference:** Extensions must request access to the narrowest permissions necessary. Don't "future proof" by requesting permissions for unimplemented features.

**Result:** Minimal permission footprint - only network access to specific API domains

## Success Metrics

✅ **Working:** Extension successfully loads and displays menu
✅ **Fast:** Loads in under 1 second
✅ **Reliable:** Direct API access, no scraping fragility
✅ **Clean:** Minimal UI focused on menu content
✅ **Maintainable:** Simple codebase, easy to update

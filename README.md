# Dentsu Kantine Menu Extension

A simple Chrome extension to quickly view the daily lunch menu from Dentsu Kantine without the clutter of ordering options.

Perfect for checking today's menu at a glance without navigating through the full ordering interface.

## Features

- 🍽️ Quick access to daily menu via browser popup
- 🎨 Clean, minimal interface
- 🔄 Fetches menu directly from the API
- ⚡ Fast and lightweight
- 📊 Displays dish names, descriptions, categories, and prices

## Installation

### Loading the Extension in Chrome

1. **Open Chrome Extensions Page**
   - Navigate to `chrome://extensions/`
   - Or click the three dots menu → More Tools → Extensions

2. **Enable Developer Mode**
   - Toggle the "Developer mode" switch in the top-right corner

3. **Load the Extension**
   - Click "Load unpacked"
   - Select the `dentsu-kantine-extention` folder
   - The extension icon should appear in your toolbar

## Usage

1. **View Menu:** Click the extension icon in your Chrome toolbar
2. **Automatic Loading:** The popup automatically fetches and displays today's menu
3. **Retry:** If loading fails, click the "Retry" button
4. **Quick Access:** Pin the extension to your toolbar for even faster access

The menu displays:
- Dish names and descriptions
- Categories (e.g., Main, Vegetarian, etc.)
- Prices in DKK
- Today's date at the bottom

## How It Works

The extension fetches menu data directly from the Dentsu Kantine API:

```
https://app-dentsu-kitchen-prd-be.azurewebsites.net/api/Dish/GetDailyDishes
```

This approach is:
- **More reliable** - Not dependent on HTML structure changes
- **Faster** - Gets JSON data directly instead of parsing HTML
- **Cleaner** - Uses the same data source as the website itself

## Configuration

The API endpoint is configured in `popup.js`:

```javascript
const CONFIG = {
    apiUrl: 'https://app-dentsu-kitchen-prd-be.azurewebsites.net/api/Dish/GetDailyDishes'
};
```

If the API endpoint changes, simply update this URL in the CONFIG object.

## Project Structure

```
dentsu-kantine-extention/
├── manifest.json          # Extension configuration (Manifest V3)
├── popup.html            # Popup UI structure
├── popup.js              # API fetching and menu display logic
├── styles.css            # Modern styling with purple theme
├── icons/                # Extension icons (fork & spoon design)
│   ├── icon16.png        # Toolbar icon
│   ├── icon48.png        # Extension management icon
│   ├── icon128.png       # Chrome Web Store icon
│   ├── icon.svg          # Source SVG
│   ├── generate_icons.py # Python script to regenerate icons
│   └── generate-icons.html # Alternative HTML-based icon generator
├── README.md             # This file
└── CLAUDE.md             # Technical documentation
```

## Troubleshooting

### Extension doesn't load
- ✅ Make sure Developer Mode is enabled in `chrome://extensions/`
- ✅ Check that all required files are present in the folder
- ✅ Look for errors in the Extensions page
- ✅ Try clicking the reload button on the extension card

### Menu doesn't display
- ✅ **Debug Console:** Right-click the extension icon → "Inspect popup" → Console tab
- ✅ **API Access:** Verify the API URL works by visiting it directly in your browser
- ✅ **Network:** Check you're on Dentsu network/VPN if required
- ✅ **Logs:** Look for "Menu data received:" in console to see the API response
- ✅ **API Changes:** Check Network tab on dentsukantine.com to verify the endpoint hasn't changed

### Common Issues

**"Failed to load menu" error:**
- The API may be temporarily unavailable
- You may need to be connected to Dentsu network/VPN
- Click "Retry" to attempt loading again

**Empty popup or no data:**
- Check console logs for specific error messages
- Verify host_permissions in manifest.json includes both domains
- Reload the extension after making any changes

**CORS errors:**
- The extension has proper host permissions configured
- Reload the extension if you recently loaded it
- Ensure both `dentsukantine.com` and `app-dentsu-kitchen-prd-be.azurewebsites.net` are in manifest.json

## Advanced Customization

### Changing the Icon

To regenerate icons with a different design:

1. Edit `icons/generate_icons.py`
2. Run: `cd icons && python3 generate_icons.py`
3. Reload the extension in Chrome

### Adding Offline Support

To cache the menu for offline viewing:

1. Add storage permission to `manifest.json`:
   ```json
   "permissions": ["activeTab", "storage"]
   ```

2. Modify `popup.js` to use Chrome storage API:
   ```javascript
   chrome.storage.local.set({ menu: menuData });
   ```

## Development

### Technologies Used
- HTML5
- CSS3
- Vanilla JavaScript
- Chrome Extension Manifest V3

### Browser Support
- Chrome (Manifest V3)
- Edge (Chromium-based)
- Brave
- Other Chromium-based browsers

## License

This is a personal convenience tool for internal use at Dentsu.

## Technical Details

### API Response Handling

The extension intelligently handles various API response formats:
- Direct array of dishes: `[{dish1}, {dish2}]`
- Wrapped in data property: `{data: [{dish1}, {dish2}]}`
- Wrapped in dishes property: `{dishes: [{dish1}, {dish2}]}`

It also tries multiple field name variations (camelCase, PascalCase) for maximum compatibility.

### Displayed Information

For each dish, the extension displays:
- **Name** - The dish title
- **Description** - Ingredients or details about the dish
- **Category** - Type of dish (if provided)
- **Price** - Cost in kr (if provided)

## Notes

- ✨ This extension is a **convenience tool** for quickly viewing the menu
- 🔒 **Privacy:** No data is collected or stored externally
- 🌐 **Network:** May require Dentsu network/VPN access
- 📡 **Data Source:** Fetches directly from the same API that dentsukantine.com uses
- 🐛 **Debugging:** Console logging is enabled (Right-click icon → Inspect popup → Console)
- ⚡ **Performance:** Lightweight with no external dependencies

## Version History

### v1.0.0 (Current) - Working ✅
- ✅ Direct API integration with GetDailyDishes endpoint
- ✅ Display dish names, descriptions, categories, and prices
- ✅ Clean purple-themed UI with gradient header
- ✅ Intelligent handling of multiple API response formats
- ✅ Error handling with retry capability
- ✅ Fork and spoon icon design
- ✅ Manifest V3 for future compatibility
- ✅ ~500 lines of code, zero external dependencies

## Contributing

This is a personal convenience tool, but suggestions are welcome! To contribute:

1. Fork the repository
2. Make your changes
3. Test thoroughly with the extension loaded in Chrome
4. Submit a pull request with a clear description

## Support

For issues or questions:
- Check the **Troubleshooting** section above
- Review console logs (Right-click extension icon → Inspect popup → Console)
- Verify the API endpoint is still correct via dentsukantine.com Network tab

---

**Made with ❤️ for the Dentsu team**

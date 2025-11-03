// Language configuration
const LANGUAGES = [
    { code: 'en', name: 'English', flag: '🇬🇧' },
    { code: 'da', name: 'Danish', flag: '🇩🇰' },
    { code: 'ja', name: 'Japanese', flag: '🇯🇵' },
    { code: 'es', name: 'Spanish', flag: '🇪🇸' },
    { code: 'fr', name: 'French', flag: '🇫🇷' },
];

// Default language
const DEFAULT_LANGUAGE = 'da';

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { LANGUAGES, DEFAULT_LANGUAGE };
}

// Configuration for the API endpoint
const CONFIG = {
    apiUrl: 'https://app-dentsu-kitchen-prd-be.azurewebsites.net/api/Dish/GetDailyDishes'
};

// Main function to fetch and display menu
async function loadMenu() {
    const loadingEl = document.getElementById('loading');
    const errorEl = document.getElementById('error');
    const menuEl = document.getElementById('menu');

    try {
        loadingEl.style.display = 'flex';
        errorEl.style.display = 'none';
        menuEl.style.display = 'none';

        // Fetch menu data from API
        const response = await fetch(CONFIG.apiUrl, {
            method: 'GET',
            headers: {
                'Accept': 'application/json',
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            throw new Error(`Failed to load menu: ${response.status} ${response.statusText}`);
        }

        const menuData = await response.json();
        console.log('Menu data received:', menuData);

        // Display menu
        loadingEl.style.display = 'none';

        if (menuData && (Array.isArray(menuData) ? menuData.length > 0 : Object.keys(menuData).length > 0)) {
            displayMenu(menuData);
            menuEl.style.display = 'block';
        } else {
            displayNoMenu();
            menuEl.style.display = 'block';
        }

    } catch (error) {
        console.error('Error loading menu:', error);
        loadingEl.style.display = 'none';
        errorEl.style.display = 'block';
        errorEl.querySelector('.error-message').textContent = error.message;
    }
}

// Parse and display menu from API response
function displayMenu(menuData) {
    const menuEl = document.getElementById('menu');
    menuEl.innerHTML = '';

    // Handle different possible response structures
    let dishes = [];

    if (Array.isArray(menuData)) {
        dishes = menuData;
    } else if (menuData.dishes && Array.isArray(menuData.dishes)) {
        dishes = menuData.dishes;
    } else if (menuData.data && Array.isArray(menuData.data)) {
        dishes = menuData.data;
    } else {
        // Try to extract any array property from the response
        for (const key in menuData) {
            if (Array.isArray(menuData[key])) {
                dishes = menuData[key];
                break;
            }
        }
    }

    if (dishes.length === 0) {
        displayNoMenu();
        return;
    }

    // Display each dish
    dishes.forEach(dish => {
        const itemDiv = document.createElement('div');
        itemDiv.className = 'menu-item';

        // Extract dish name (try various possible field names)
        const dishName = dish.name || dish.dishName || dish.title || dish.Name || dish.DishName || 'Menu Item';
        const title = document.createElement('h3');
        title.textContent = dishName;
        itemDiv.appendChild(title);

        // Extract description (try various possible field names)
        const description = dish.description || dish.Description || dish.details || dish.Details || dish.ingredients || dish.Ingredients;
        if (description) {
            const desc = document.createElement('p');
            desc.textContent = description;
            itemDiv.appendChild(desc);
        }

        // Extract price if available
        const price = dish.price || dish.Price;
        if (price) {
            const priceEl = document.createElement('p');
            priceEl.className = 'price';
            priceEl.textContent = typeof price === 'number' ? `${price} kr` : price;
            itemDiv.appendChild(priceEl);
        }

        // Extract category if available
        const category = dish.category || dish.Category || dish.type || dish.Type;
        if (category) {
            const categoryEl = document.createElement('span');
            categoryEl.className = 'category';
            categoryEl.textContent = category;
            itemDiv.insertBefore(categoryEl, title);
        }

        menuEl.appendChild(itemDiv);
    });

    // Add date footer
    const dateDiv = document.createElement('div');
    dateDiv.className = 'menu-date';

    // Try to get date from API response
    let menuDate = menuData.date || menuData.Date || menuData.menuDate || menuData.MenuDate;

    if (menuDate) {
        const date = new Date(menuDate);
        dateDiv.textContent = date.toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });
    } else {
        dateDiv.textContent = `Updated: ${new Date().toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        })}`;
    }

    menuEl.appendChild(dateDiv);
}

// Display message when no menu found
function displayNoMenu() {
    const menuEl = document.getElementById('menu');
    menuEl.innerHTML = `
        <div class="no-menu">
            <p>No menu available today.</p>
            <p>The kitchen may be closed or the menu hasn't been updated yet.</p>
        </div>
    `;
}

// Retry button handler
document.addEventListener('DOMContentLoaded', () => {
    loadMenu();

    document.getElementById('retry')?.addEventListener('click', () => {
        loadMenu();
    });
});

// DOM elements
const categorySelect = document.getElementById('categorySelect');
const sourceSelect = document.getElementById('sourceSelect');
const searchQuery = document.getElementById('searchQuery');
const searchBtn = document.getElementById('searchBtn');
const selectAllBtn = document.getElementById('selectAllBtn');
const clearBtn = document.getElementById('clearBtn');
const statusDiv = document.getElementById('status');

let allSources = {};

// Show status message
function showStatus(message, type = 'info') {
    statusDiv.textContent = message;
    statusDiv.className = `status ${type}`;
    setTimeout(() => {
        statusDiv.style.display = 'none';
    }, 5000);
}

// Load categories on page load
async function loadCategories() {
    try {
        const response = await fetch('/api/sources');
        allSources = await response.json();
        
        categorySelect.innerHTML = '<option value="">-- Select a category --</option>';
        Object.keys(allSources).forEach(category => {
            const option = document.createElement('option');
            option.value = category;
            option.textContent = category;
            categorySelect.appendChild(option);
        });
    } catch (error) {
        showStatus('Failed to load categories', 'error');
        console.error('Error loading categories:', error);
    }
}

// Load sources when category changes
categorySelect.addEventListener('change', () => {
    const category = categorySelect.value;
    sourceSelect.innerHTML = '';
    
    if (!category) {
        sourceSelect.innerHTML = '<option value="">Select a category first</option>';
        return;
    }
    
    const sources = allSources[category] || {};
    const sourceNames = Object.keys(sources);
    
    if (sourceNames.length === 0) {
        sourceSelect.innerHTML = '<option value="">No sources available</option>';
        return;
    }
    
    sourceNames.forEach(sourceName => {
        const option = document.createElement('option');
        option.value = sourceName;
        option.textContent = sourceName;
        sourceSelect.appendChild(option);
    });
    
    showStatus(`Loaded ${sourceNames.length} sources`, 'success');
});

// Select all sources
selectAllBtn.addEventListener('click', () => {
    for (let option of sourceSelect.options) {
        option.selected = true;
    }
    showStatus('All sources selected', 'success');
});

// Clear selection
clearBtn.addEventListener('click', () => {
    for (let option of sourceSelect.options) {
        option.selected = false;
    }
    showStatus('Selection cleared', 'info');
});

// Open selected sources
searchBtn.addEventListener('click', async () => {
    const category = categorySelect.value;
    const query = searchQuery.value.trim();
    const selectedSources = Array.from(sourceSelect.selectedOptions).map(opt => opt.value);
    
    if (!category) {
        showStatus('Please select a category', 'error');
        return;
    }
    
    if (selectedSources.length === 0) {
        showStatus('Please select at least one source', 'error');
        return;
    }
    
    showStatus(`Opening ${selectedSources.length} source(s)...`, 'info');
    
    // Open each source in a new tab
    for (const source of selectedSources) {
        try {
            const response = await fetch(
                `/api/search?category=${encodeURIComponent(category)}&source=${encodeURIComponent(source)}&query=${encodeURIComponent(query)}`
            );
            const data = await response.json();
            
            if (data.search_url) {
                window.open(data.search_url, '_blank');
            }
        } catch (error) {
            console.error(`Error opening ${source}:`, error);
        }
        
        // Small delay to avoid overwhelming the browser
        await new Promise(resolve => setTimeout(resolve, 100));
    }
    
    showStatus(`Opened ${selectedSources.length} source(s) in new tabs`, 'success');
});

// Allow Enter key in search input
searchQuery.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        searchBtn.click();
    }
});

// Initialize
loadCategories();

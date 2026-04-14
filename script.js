// =============================================
// NeoDiner - Clean & Working Script
// =============================================

// Hamburger Menu Toggle
function toggleMenu() {
    const navbar = document.querySelector('.navbar');
    if (navbar) navbar.classList.toggle('active');
}

// Tab Switching for Menu Categories
const tabs = document.querySelectorAll('.menu-tab');
const categories = document.querySelectorAll('.menu-category');

tabs.forEach(tab => {
    tab.addEventListener('click', () => {
        tabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');

        categories.forEach(cat => cat.classList.remove('active'));
        const activeCat = document.getElementById(tab.dataset.category);
        if (activeCat) activeCat.classList.add('active');
    });
});

// Initialize first tab on page load
document.addEventListener('DOMContentLoaded', () => {
    if (tabs.length > 0) {
        tabs[0].click();
    }
});

// =============================================
// BOOKING MODAL
// =============================================
const modal = document.getElementById('bookingModal');
const bookBtn = document.getElementById('bookTableBtn');
const closeModal = document.querySelector('.close-modal');

if (bookBtn) {
    bookBtn.addEventListener('click', () => {
        modal.style.display = 'flex';
    });
}

if (closeModal) {
    closeModal.addEventListener('click', () => {
        modal.style.display = 'none';
    });
}

// Close modal when clicking outside
window.addEventListener('click', (e) => {
    if (e.target === modal) {
        modal.style.display = 'none';
    }
});

// Prevent selecting past dates
document.addEventListener('DOMContentLoaded', () => {
    const dateInput = document.getElementById('bookingDate');
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.min = today;
    }
});

// =============================================
// FLASH MESSAGES (för bokningsbekräftelse)
// =============================================
document.addEventListener('DOMContentLoaded', () => {
    const urlParams = new URLSearchParams(window.location.search);
    const flashMessage = urlParams.get('flash');
    const flashCategory = urlParams.get('category') || 'success';

    if (flashMessage) {
        const flashContainer = document.getElementById('flashMessages');
        if (flashContainer) {
            const div = document.createElement('div');
            div.style.padding = '12px';
            div.style.margin = '15px 0';
            div.style.borderRadius = '8px';
            div.style.textAlign = 'center';
            div.style.background = flashCategory === 'success' 
                ? 'rgba(127,255,212,0.2)' 
                : 'rgba(255,100,100,0.2)';
            div.style.color = flashCategory === 'success' 
                ? '#7fffd4' 
                : '#ff8888';
            div.style.fontWeight = '500';
            div.textContent = decodeURIComponent(flashMessage);
            
            flashContainer.appendChild(div);

            // Ta bort meddelandet automatiskt efter 6 sekunder
            setTimeout(() => {
                div.style.transition = 'opacity 0.6s ease';
                div.style.opacity = '0';
                setTimeout(() => div.remove(), 600);
            }, 6000);
        }
    }
});

console.log('✅ NeoDiner script loaded successfully');
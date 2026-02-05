// Student Complaint Management System - JavaScript Functions

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips and popovers
    initializeBootstrapElements();
    
    // Handle form submissions
    setupFormHandlers();
    
    // Setup dynamic status updates
    setupStatusUpdates();
    
    // Smooth scroll behavior
    setupSmoothScroll();
});

/**
 * Initialize Bootstrap tooltips and popovers
 */
function initializeBootstrapElements() {
    // Initialize all tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize all popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

/**
 * Setup form validation and handlers
 */
function setupFormHandlers() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        // Add client-side validation
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
        
        // Clear validation on input change
        const inputs = form.querySelectorAll('input, textarea, select');
        inputs.forEach(input => {
            input.addEventListener('change', function() {
                this.classList.remove('is-invalid');
            });
        });
    });
}

/**
 * Handle AJAX status updates for complaints
 */
function setupStatusUpdates() {
    const statusSelects = document.querySelectorAll('[data-complaint-id]');
    
    statusSelects.forEach(select => {
        select.addEventListener('change', function() {
            const complaintId = this.getAttribute('data-complaint-id');
            const newStatus = this.value;
            
            updateComplaintStatus(complaintId, newStatus);
        });
    });
}

/**
 * Update complaint status via AJAX
 * @param {number} complaintId - The complaint ID
 * @param {string} status - The new status
 */
function updateComplaintStatus(complaintId, status) {
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    
    fetch(`/api/complaint/${complaintId}/status/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
            'X-CSRFToken': csrfToken
        },
        body: `status=${status}`
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Status updated successfully!', 'success');
        } else {
            showNotification('Failed to update status', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('An error occurred', 'error');
    });
}

/**
 * Show a notification toast
 * @param {string} message - The message to display
 * @param {string} type - The notification type (success, error, warning, info)
 */
function showNotification(message, type = 'info') {
    const toastHtml = `
        <div class="toast align-items-center text-white bg-${getToastClass(type)}" role="alert">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    const container = document.getElementById('toast-container');
    if (!container) {
        const newContainer = document.createElement('div');
        newContainer.id = 'toast-container';
        newContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        document.body.appendChild(newContainer);
    }
    
    const toastElement = document.createElement('div');
    toastElement.innerHTML = toastHtml;
    document.getElementById('toast-container').appendChild(toastElement);
    
    const toast = new bootstrap.Toast(toastElement.querySelector('.toast'));
    toast.show();
    
    // Remove element after toast is hidden
    toastElement.addEventListener('hidden.bs.toast', function() {
        toastElement.remove();
    });
}

/**
 * Get Bootstrap toast class based on type
 * @param {string} type - The notification type
 * @returns {string} Bootstrap class name
 */
function getToastClass(type) {
    const classes = {
        'success': 'success',
        'error': 'danger',
        'warning': 'warning',
        'info': 'info'
    };
    return classes[type] || 'info';
}

/**
 * Setup smooth scroll behavior for anchor links
 */
function setupSmoothScroll() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href !== '#' && document.querySelector(href)) {
                e.preventDefault();
                document.querySelector(href).scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
}

/**
 * Format date to readable format
 * @param {string} dateString - ISO date string
 * @returns {string} Formatted date
 */
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

/**
 * Validate email format
 * @param {string} email - Email address to validate
 * @returns {boolean} True if valid
 */
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Confirm before deleting
 * @param {string} itemName - Name of the item to delete
 * @returns {boolean} User confirmation
 */
function confirmDelete(itemName) {
    return confirm(`Are you sure you want to delete "${itemName}"? This action cannot be undone.`);
}

/**
 * Clear all form inputs
 * @param {HTMLFormElement} form - The form to clear
 */
function clearForm(form) {
    form.reset();
    form.classList.remove('was-validated');
}

/**
 * Enable/Disable form inputs
 * @param {HTMLFormElement} form - The form
 * @param {boolean} disabled - Whether to disable
 */
function setFormDisabled(form, disabled) {
    const inputs = form.querySelectorAll('input, textarea, select, button');
    inputs.forEach(input => {
        input.disabled = disabled;
    });
}

/**
 * Get form data as object
 * @param {HTMLFormElement} form - The form
 * @returns {Object} Form data as object
 */
function getFormData(form) {
    const formData = new FormData(form);
    const data = {};
    for (let [key, value] of formData.entries()) {
        if (data[key]) {
            if (Array.isArray(data[key])) {
                data[key].push(value);
            } else {
                data[key] = [data[key], value];
            }
        } else {
            data[key] = value;
        }
    }
    return data;
}

/**
 * Search and filter table rows
 * @param {string} inputId - ID of search input
 * @param {string} tableId - ID of table to search
 * @param {number} columnIndex - Column index to search (optional, searches all if not provided)
 */
function setupTableSearch(inputId, tableId, columnIndex = null) {
    const input = document.getElementById(inputId);
    const table = document.getElementById(tableId);
    
    if (!input || !table) return;
    
    input.addEventListener('keyup', function() {
        const searchTerm = this.value.toLowerCase();
        const rows = table.querySelectorAll('tbody tr');
        
        rows.forEach(row => {
            let match = false;
            
            if (columnIndex !== null) {
                const cell = row.cells[columnIndex];
                if (cell && cell.textContent.toLowerCase().includes(searchTerm)) {
                    match = true;
                }
            } else {
                const cells = row.querySelectorAll('td');
                cells.forEach(cell => {
                    if (cell.textContent.toLowerCase().includes(searchTerm)) {
                        match = true;
                    }
                });
            }
            
            row.style.display = match ? '' : 'none';
        });
    });
}

/**
 * Highlight matching text in table
 * @param {string} searchTerm - Text to highlight
 * @param {string} tableId - Table ID
 */
function highlightTableMatches(searchTerm, tableId) {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    table.querySelectorAll('tbody tr').forEach(row => {
        row.querySelectorAll('td').forEach(cell => {
            let text = cell.textContent;
            const re = new RegExp(`(${searchTerm})`, 'gi');
            cell.innerHTML = text.replace(re, '<mark>$1</mark>');
        });
    });
}

/**
 * Add loading spinner to button
 * @param {HTMLButtonElement} button - The button element
 */
function addButtonSpinner(button) {
    button.disabled = true;
    const spinner = document.createElement('span');
    spinner.className = 'spinner-border spinner-border-sm me-2';
    spinner.setAttribute('role', 'status');
    spinner.setAttribute('aria-hidden', 'true');
    button.insertBefore(spinner, button.firstChild);
}

/**
 * Remove loading spinner from button
 * @param {HTMLButtonElement} button - The button element
 */
function removeButtonSpinner(button) {
    button.disabled = false;
    const spinner = button.querySelector('.spinner-border');
    if (spinner) spinner.remove();
}

/**
 * Check if element is in viewport
 * @param {HTMLElement} element - The element to check
 * @returns {boolean} True if visible in viewport
 */
function isElementInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

// Export functions for use in HTML
window.updateComplaintStatus = updateComplaintStatus;
window.showNotification = showNotification;
window.confirmDelete = confirmDelete;
window.clearForm = clearForm;
window.setupTableSearch = setupTableSearch;
window.addButtonSpinner = addButtonSpinner;
window.removeButtonSpinner = removeButtonSpinner;

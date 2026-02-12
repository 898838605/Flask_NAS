// Login page JavaScript
document.addEventListener('DOMContentLoaded', function() {
    const errorMessage = document.getElementById('errorMessage');
    const form = document.querySelector('form');
    
    // Check if there was a login error
    if (window.location.search.includes('error=1')) {
        errorMessage.style.display = 'block';
    }
    
    // Form submission animation
    form.addEventListener('submit', function() {
        const btn = document.querySelector('.btn');
        btn.style.opacity = '0.7';
        btn.textContent = '登录中...';
    });
});
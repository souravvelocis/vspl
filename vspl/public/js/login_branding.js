// This script runs after the page document is fully loaded
$(document).ready(function() {

    // --- CONFIGURATION ---
    // Enter the text you want to appear on the login screen here.
    var newBrandName = "GMR";
    // --------------------

    // Find the element with the class 'brand-text' inside the navbar
    // and change its text to your new brand name.
    var brandTextElement = $('.navbar-brand .brand-text');

    if (brandTextElement.length) {
        brandTextElement.text(newBrandName);
    }

    // Optional: Also change the browser tab title for a more professional look
    document.title = newBrandName + " Login";

});
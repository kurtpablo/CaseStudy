document.addEventListener('DOMContentLoaded', function () {
    // DOM is ready, add event listeners
    const requestForm = document.getElementById('request-form');

   requestForm.addEventListener('submit', function (event) {
    event.preventDefault(); // Prevent the form from submitting

    // Perform your login logic here
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    // Example: Validate the email and password
    if (email && password) {
        // Submit the form or perform an AJAX request to the server
        requestForm.submit();
    } else {
        alert('Please enter both email and password.');
    }
});
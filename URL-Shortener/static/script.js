
const form = document.getElementById('shorten-form');
const urlInput = document.getElementById('url-input');
const message = document.getElementById('message');
const result = document.getElementById('result');
const shortUrlInput = document.getElementById('short-url');
const copyButton = document.getElementById('copy-button');
const openLink = document.getElementById('open-link');

// Listen for the form submission
form.addEventListener('submit', async function (event) {
    event.preventDefault();

    const originalUrl = urlInput.value.trim();

    message.textContent = 'Shortening your URL...';
    result.hidden = true;

    try {
        // Send the URL to our Flask backend
        const response = await fetch('/shorten', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                url: originalUrl
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Something went wrong.');
        }

        // Display the shortened URL
        shortUrlInput.value = data.short_url;
        openLink.href = data.short_url;

        result.hidden = false;
        message.textContent = 'Your URL has been shortened successfully!';

    } catch (error) {
        message.textContent = error.message;
    }
});

// Copy the shortened URL
copyButton.addEventListener('click', async function () {
    try {
        await navigator.clipboard.writeText(shortUrlInput.value);
        message.textContent = 'Shortened URL copied!';
    } catch (error) {
        message.textContent = 'Unable to copy. Please copy the URL manually.';
    }
});

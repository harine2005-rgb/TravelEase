// ========================================
// TRAVELEASE - BOOKING JAVASCRIPT
// ========================================

// Get booking form
const bookingForm = document.getElementById("bookingForm");

// Get input fields
const destinationInput = document.getElementById("destination");
const checkinInput = document.getElementById("checkin");
const checkoutInput = document.getElementById("checkout");
const guestsInput = document.getElementById("guests");

// ========================================
// GET TODAY'S LOCAL DATE
// ========================================

function getTodayDate() {
    const today = new Date();

    const year = today.getFullYear();
    const month = String(today.getMonth() + 1).padStart(2, "0");
    const day = String(today.getDate()).padStart(2, "0");

    return `${year}-${month}-${day}`;
}

const today = getTodayDate();

checkinInput.min = today;
checkoutInput.min = today;

// Update checkout date
checkinInput.addEventListener("change", function () {

    checkoutInput.min = checkinInput.value;

    if (checkoutInput.value && checkoutInput.value <= checkinInput.value) {
        checkoutInput.value = "";
    }

});

// ========================================
// BOOKING FORM SUBMISSION
// ========================================

bookingForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    // Check login
    const token = localStorage.getItem("travelAccessToken");

    if (!token) {
        alert("Please login before booking your trip.");
        window.location.href = "/login";
        return;
    }

    // Get booking details
    const destination = destinationInput.value.trim();
    const checkin = checkinInput.value;
    const checkout = checkoutInput.value;
    const guests = Number(guestsInput.value);

    // Validate destination
    if (destination.length < 2) {
        alert("Please enter a valid destination.");
        destinationInput.focus();
        return;
    }

    // Validate dates
    if (!checkin || !checkout) {
        alert("Please select both check-in and check-out dates.");
        return;
    }

    if (checkin < today) {
        alert("Check-in date cannot be in the past.");
        return;
    }

    if (checkout <= checkin) {
        alert("Check-out must be after check-in.");
        return;
    }

    // Validate guests
    if (!Number.isInteger(guests) || guests < 1 || guests > 20) {
        alert("Please enter between 1 and 20 guests.");
        guestsInput.focus();
        return;
    }

    // Prepare booking data
    const bookingData = {
        destination: destination,
        checkin: checkin,
        checkout: checkout,
        guests: guests
    };

    // Disable button during submission
    const submitButton = bookingForm.querySelector(
        'button[type="submit"], input[type="submit"]'
    );

    if (submitButton) {
        submitButton.disabled = true;
        submitButton.textContent = "Processing...";
    }

    try {

        // Send booking to FastAPI backend
        const response = await fetch("/api/bookings/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },

            body: JSON.stringify(bookingData)

        });

        const result = await response.json();

        // Handle authentication error
        if (response.status === 401 || response.status === 403) {

            localStorage.removeItem("travelAccessToken");
            localStorage.removeItem("travelUser");

            alert("Your login session has expired. Please login again.");

            window.location.href = "/login";

            return;
        }

        // Handle other errors
        if (!response.ok) {
            throw new Error(result.detail || result.message || "Booking failed.");
        }

        // Booking successful
        alert(
            "BOOKING CONFIRMED!\n\n" +
            "Booking ID: " + result.booking_id + "\n" +
            "Destination: " + destination + "\n" +
            "Check-in: " + checkin + "\n" +
            "Check-out: " + checkout + "\n" +
            "Guests: " + guests
        );

        // Reset form
        bookingForm.reset();

        checkoutInput.min = today;

        console.log("Booking saved successfully:", result);

    } catch (error) {

        console.error("Booking Error:", error);

        alert("Unable to complete booking.\n\n" + error.message);

    } finally {

        if (submitButton) {
            submitButton.disabled = false;
            submitButton.textContent = "Book Now";
        }

    }

});

// ========================================
// WEBSITE INITIALIZATION
// ========================================

console.log("TravelEase booking system connected to FastAPI!");

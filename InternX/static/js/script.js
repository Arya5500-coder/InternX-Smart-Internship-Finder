// ================= SAVE INTERNSHIP =================

function saveInternship(button) {

    if (button.innerText.includes("Saved")) {

        button.innerText = "♡ Save";
        button.style.color = "#333333";

    } else {

        button.innerText = "♥ Saved";
        button.style.color = "#2f3437";

    }

}


// ================= APPLY INTERNSHIP =================

function applyInternship(title) {

    alert(
        "Application started for:\n\n" +
        title +
        "\n\nGood luck! 🚀"
    );

}


// ================= SEARCH =================

const searchInput =
    document.getElementById("internshipSearch");

const locationFilter =
    document.getElementById("locationFilter");

const internshipCards =
    document.querySelectorAll(".internship-card");

const noResults =
    document.getElementById("noResults");


function filterInternships() {

    if (!searchInput) {
        return;
    }

    const searchText =
        searchInput.value.toLowerCase().trim();

    const location =
        locationFilter
            ? locationFilter.value
            : "all";

    let visibleCards = 0;


    internshipCards.forEach(card => {

        const cardText =
            card.dataset.search.toLowerCase();

        const cardLocation =
            card.dataset.location;


        const matchesSearch =
            cardText.includes(searchText);


        const matchesLocation =
            location === "all" ||
            cardLocation === location;


        if (matchesSearch && matchesLocation) {

            card.style.display = "block";

            visibleCards++;

        } else {

            card.style.display = "none";

        }

    });


    if (noResults) {

        if (visibleCards === 0) {

            noResults.style.display = "block";

        } else {

            noResults.style.display = "none";

        }

    }

}


// ================= LIVE SEARCH =================

if (searchInput) {

    searchInput.addEventListener(
        "input",
        filterInternships
    );

}


if (locationFilter) {

    locationFilter.addEventListener(
        "change",
        filterInternships
    );

}
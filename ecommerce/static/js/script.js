let selectedCategory = "";

function filterProducts() {

    let input = document.getElementById("search").value.toLowerCase();

    let products = document.getElementsByClassName("product-card");

    let found = 0;

    for (let i = 0; i < products.length; i++) {

        let name = products[i].getElementsByTagName("h3")[0].innerText.toLowerCase();

        let category = products[i].getAttribute("data-category").toLowerCase();

        let categoryMatch = selectedCategory === "" || category === selectedCategory.toLowerCase();

        let searchMatch = name.includes(input);

        if (categoryMatch && searchMatch) {
            products[i].style.display = "";
            found++;
        } else {
            products[i].style.display = "none";
        }
    }

    let message = document.getElementById("no-results");

    if (message) {
        message.style.display = found === 0 ? "block" : "none";
    }
}

function searchProducts() {
    filterProducts();
}

document.addEventListener("DOMContentLoaded", function () {

    let categories = document.getElementsByClassName("category-item");

    for (let i = 0; i < categories.length; i++) {

        categories[i].addEventListener("click", function () {

            selectedCategory = this.getAttribute("data-category");

            filterProducts();

            document.getElementById("products").scrollIntoView({
                behavior: "smooth"
            });

        });

    }

});

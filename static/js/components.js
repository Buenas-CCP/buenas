document.addEventListener("click", function (event) {
    if (event.target.classList.contains("message-close")) {
        event.target.closest(".message").remove();
    }
});
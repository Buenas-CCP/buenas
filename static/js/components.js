document.addEventListener("click", function (event) {
    const target = event.target;
    if (!(target instanceof Element)) {
        return;
    }

    if (target.matches("[data-password-toggle]")) {
        const input = document.getElementById(
            target.getAttribute("data-password-toggle"),
        );
        if (!input) {
            return;
        }

        const isVisible = input.type === "text";
        input.type = isVisible ? "password" : "text";
        target.textContent = isVisible ? "Mostrar" : "Ocultar";
        target.setAttribute("aria-pressed", String(!isVisible));
    }
});

document.addEventListener("input", function (event) {
    const input = event.target;
    if (!(input instanceof HTMLInputElement)) {
        return;
    }

    const form = input.closest("form");
    const password = form && form.querySelector(
        '[name="senha"], [name="new_password1"]',
    );
    const confirmation = form && form.querySelector(
        '[name="confirmar_senha"], [name="new_password2"]',
    );
    const status = form && form.querySelector("[data-password-match]");
    if (!password || !confirmation || !status) {
        return;
    }

    if (!confirmation.value) {
        status.textContent = "";
        status.classList.remove("text-success", "text-danger");
        return;
    }

    const matches = password.value === confirmation.value;
    status.textContent = matches
        ? "As senhas coincidem."
        : "As senhas não coincidem.";
    status.classList.toggle("text-success", matches);
    status.classList.toggle("text-danger", !matches);
});
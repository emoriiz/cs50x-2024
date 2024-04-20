
// Funktion zum Umschalten des Modus und Speichern im Local Storage
function toggleDarkMode() {
var body = document.body;
body.classList.toggle("dark-mode");
var modeButton = document.getElementById("modeButton");
if (body.classList.contains("dark-mode")) {
    modeButton.textContent = "Light Mode";
    localStorage.setItem("mode", "dark");
} else {
    modeButton.textContent = "Dark Mode";
    localStorage.setItem("mode", "light");
}
}

// Beim Laden der Seite überprüfen, ob ein Modus im Local Storage gespeichert ist
window.onload = function() {
var mode = localStorage.getItem("mode");
if (mode === "dark") {
    toggleDarkMode();
}
};

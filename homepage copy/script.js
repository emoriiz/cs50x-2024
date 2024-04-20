
<!-- Function for switching the mode and saving in local storage -->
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

<!-- When loading the page, check if a mode is saved in local storage -->
window.onload = function() {
var mode = localStorage.getItem("mode");
if (mode === "dark") {
    toggleDarkMode();
}
};

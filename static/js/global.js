document.getElementById("sidebar-toggle")?.addEventListener("click", () => {
  const sidebar = document.getElementById("sidebar");
  sidebar.classList.toggle("show");
});

// Simple toast dismissal after 5s
setTimeout(() => {
  const toasts = document.querySelectorAll(".toast");
  toasts.forEach(t => t.style.opacity = "0");
  setTimeout(() => {
    toasts.forEach(t => t.remove());
  }, 1000);
}, 5000);

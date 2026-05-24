// Переключение темы: добавляем/убираем класс "light" на <html>
// По умолчанию — тёмная тема (без класса)
function toggleTheme() {
  document.documentElement.classList.toggle("light");
}

// Мобильное меню
function openMenu() {
  document.getElementById("mobile-menu").classList.add("open");
  document.getElementById("menu-backdrop").classList.add("open");
}

function closeMenu() {
  document.getElementById("mobile-menu").classList.remove("open");
  document.getElementById("menu-backdrop").classList.remove("open");
}

// Поиск
function openSearch() {
  document.getElementById("search-overlay").classList.add("open");
}

function closeSearch() {
  document.getElementById("search-overlay").classList.remove("open");
}









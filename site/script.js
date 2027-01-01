const menu = document.getElementById("menu");

document.getElementById("open-menu").addEventListener("click", () => menu.showModal());

// Any click closes the menu: a link, the close button or the empty space.
menu.addEventListener("click", () => menu.close());

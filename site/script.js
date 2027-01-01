const menu = document.getElementById("menu");
const lightbox = document.getElementById("lightbox");
const enlargedImage = new Image();
lightbox.append(enlargedImage);

function enlargeImage(event) {
    // Leave "open in new tab" and "open in new window" clicks to the browser.
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;

    event.preventDefault();
    // Otherwise the previous picture stays visible while the new one loads.
    enlargedImage.removeAttribute("src");
    enlargedImage.src = event.currentTarget.href;
    enlargedImage.alt = event.currentTarget.querySelector("img").alt;
    lightbox.showModal();
}

document.getElementById("open-menu").addEventListener("click", () => menu.showModal());

for (const link of document.querySelectorAll(".gallery a")) {
    link.addEventListener("click", enlargeImage);
}

// Any click closes an open dialog: a link, the close button or the empty space.
for (const dialog of [menu, lightbox]) {
    dialog.addEventListener("click", () => dialog.close());
}

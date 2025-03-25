/* Toggle between showing and hiding the navigation menu links when the user clicks on the hamburger menu / bar icon */
function myFunction() {
  var x = document.getElementById("myLinks");
  if (x.style.display === "block") {
    x.style.display = "none";
  } else {
    x.style.display = "block";
  }
}

const openPopupButtons = document.querySelectorAll('.openPopup');
const closePopupButtons = document.querySelectorAll('.closePopup');
const popup = document.getElementById('popup');

openPopupButtons.forEach(button => {
    button.addEventListener('click', () => {
        popup.style.display = 'flex';
    });
});

closePopupButtons.forEach(button => {
    button.addEventListener('click', () => {
        popup.style.display = 'none';
    });
});

window.addEventListener('click', (event) => {
    if (event.target === popup) {
        popup.style.display = 'none';
    }
});

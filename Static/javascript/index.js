window.onscroll = function () {
  const btn = document.getElementById("scrollToTopBtn");
  if (document.body.scrollTop > 400 || document.documentElement.scrollTop > 400) {
    btn.style.display = "block";
  } else {
    btn.style.display = "none";
  }
};

document.getElementById("scrollToTopBtn").onclick = function () {
  window.scrollTo({
    top: 0,
    behavior: "smooth"
  });
};

document.querySelectorAll('.heart-btn').forEach(btn => {
    btn.addEventListener('click', function () {
      this.classList.toggle('active');
    });
  });


  const filterLinks = document.querySelectorAll('.control-menu a');
    const menuItems = document.querySelectorAll('.menu-item');

    filterLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault(); 
            const filter = this.dataset.filter;

            menuItems.forEach(item => {
                if (filter === 'all') {
                    item.style.display = 'block';
                } else {
                    const category = item.dataset.category;
                    if (category === filter) {
                        item.style.display = 'block';
                    } else {
                        item.style.display = 'none';
                    }
                }
            });
        });
    });
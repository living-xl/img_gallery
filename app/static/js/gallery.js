(function () {
    const lightbox = document.getElementById('lightbox');
    const lightboxContent = document.getElementById('lightbox-content');
    const lightboxClose = document.getElementById('lightbox-close');
    const lightboxPrev = document.getElementById('lightbox-prev');
    const lightboxNext = document.getElementById('lightbox-next');

    if (!lightbox) return;

    let currentIndex = -1;
    let items = [];

    function collectItems() {
        items = [];
        document.querySelectorAll('.media-card[data-src]').forEach(function (el) {
            items.push({
                type: el.dataset.type,
                src: el.dataset.src,
                name: el.querySelector('.card-name').textContent
            });
        });
    }

    function showItem(index) {
        if (index < 0 || index >= items.length) return;
        currentIndex = index;
        const item = items[index];
        lightboxContent.innerHTML = '';

        if (item.type === 'image') {
            const img = document.createElement('img');
            img.src = item.src;
            img.alt = item.name;
            lightboxContent.appendChild(img);
        } else {
            const video = document.createElement('video');
            video.src = item.src;
            video.controls = true;
            video.autoplay = true;
            lightboxContent.appendChild(video);
        }

        lightbox.classList.remove('hidden');
        document.body.style.overflow = 'hidden';
    }

    function closeLightbox() {
        lightbox.classList.add('hidden');
        lightboxContent.innerHTML = '';
        document.body.style.overflow = '';
        currentIndex = -1;
    }

    function prevItem() {
        if (currentIndex > 0) showItem(currentIndex - 1);
    }

    function nextItem() {
        if (currentIndex < items.length - 1) showItem(currentIndex + 1);
    }

    // Click on media card to open lightbox
    document.addEventListener('click', function (e) {
        const card = e.target.closest('.media-card[data-src]');
        if (!card) return;
        e.preventDefault();
        collectItems();
        const idx = parseInt(card.dataset.index, 10);
        showItem(isNaN(idx) ? 0 : idx);
    });

    lightboxClose.addEventListener('click', closeLightbox);
    lightboxPrev.addEventListener('click', prevItem);
    lightboxNext.addEventListener('click', nextItem);

    // Click backdrop to close
    lightbox.addEventListener('click', function (e) {
        if (e.target === lightbox) closeLightbox();
    });

    // Keyboard navigation
    document.addEventListener('keydown', function (e) {
        if (lightbox.classList.contains('hidden')) return;
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowLeft') prevItem();
        if (e.key === 'ArrowRight') nextItem();
    });

    // Fullscreen on double-click
    lightboxContent.addEventListener('dblclick', function () {
        const el = lightboxContent.querySelector('img, video');
        if (!el) return;
        if (el.requestFullscreen) {
            el.requestFullscreen();
        } else if (el.webkitRequestFullscreen) {
            el.webkitRequestFullscreen();
        }
    });
})();

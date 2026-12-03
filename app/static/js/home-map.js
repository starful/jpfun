/**
 * JPFun home map — all activities on one map, category-colored pins.
 */
import {
    initGoogleMap,
    renderHomeMarkers,
    filterHomeMarkersByActivity,
    closeInfoWindow,
} from './map-core.js';

const mapRoot = document.getElementById('map');
const params = new URLSearchParams(window.location.search);
let currentLang = params.get('lang') || document.documentElement.lang || 'en';
if (!['en', 'ko'].includes(currentLang)) currentLang = 'en';

let currentCategory = 'all';

async function loadItems() {
    const res = await fetch(`/api/items?lang=${currentLang}`);
    const data = await res.json();
    const key = Object.keys(data).find(k => Array.isArray(data[k]));
    return data[key] || [];
}

function syncActiveButton() {
    document.querySelectorAll('.lp-map-filter .theme-button').forEach(btn => {
        btn.classList.toggle('active', (btn.dataset.activity || 'all') === currentCategory);
    });
}

function bindFilterButtons() {
    document.querySelectorAll('.lp-map-filter .theme-button').forEach(btn => {
        btn.addEventListener('click', () => {
            currentCategory = btn.dataset.activity || 'all';
            syncActiveButton();
            closeInfoWindow();
            filterHomeMarkersByActivity(currentCategory);
        });
    });
}

async function initHomeMap() {
    try {
        const items = await loadItems();
        const mapId = mapRoot?.dataset.mapId || '';
        await initGoogleMap(mapId, { lat: 36.2048, lng: 138.2529 }, 5);
        await renderHomeMarkers(items);
        bindFilterButtons();
        syncActiveButton();
        filterHomeMarkersByActivity(currentCategory);
    } catch (err) {
        console.error('JPFun home map failed', err);
    }
}

if (mapRoot) initHomeMap();

<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>CHINAR.UZ — Мебель</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #0e0e0e;
    --surface: #161616;
    --card: #1c1c1c;
    --border: #2a2a2a;
    --gold: #c9a96e;
    --gold2: #e8c98a;
    --white: #f0ece4;
    --gray: #888;
    --red: #e05a5a;
    --green: #5ab87a;
  }
 
  * { margin: 0; padding: 0; box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
 
  body {
    background: var(--bg);
    color: var(--white);
    font-family: 'Montserrat', sans-serif;
    font-size: 14px;
    min-height: 100vh;
    overflow-x: hidden;
  }
 
  /* ── LANGUAGE SCREEN ── */
  #lang-screen {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 100vh;
    padding: 40px 24px;
    background: radial-gradient(ellipse at 50% 30%, #1e1710 0%, #0e0e0e 70%);
  }
 
  .logo-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 52px;
    font-weight: 700;
    color: var(--gold);
    letter-spacing: 6px;
    margin-bottom: 4px;
  }
 
  .logo-sub {
    font-size: 11px;
    letter-spacing: 4px;
    color: var(--gray);
    text-transform: uppercase;
    margin-bottom: 60px;
  }
 
  .lang-label {
    font-size: 12px;
    letter-spacing: 3px;
    color: var(--gray);
    text-transform: uppercase;
    margin-bottom: 24px;
  }
 
  .lang-btns {
    display: flex;
    flex-direction: column;
    gap: 12px;
    width: 100%;
    max-width: 280px;
  }
 
  .lang-btn {
    background: var(--card);
    border: 1px solid var(--border);
    color: var(--white);
    font-family: 'Montserrat', sans-serif;
    font-size: 14px;
    font-weight: 500;
    letter-spacing: 2px;
    padding: 16px;
    border-radius: 2px;
    cursor: pointer;
    transition: all 0.2s;
    text-transform: uppercase;
  }
 
  .lang-btn:active { background: var(--gold); color: #0e0e0e; border-color: var(--gold); }
 
  /* ── APP SHELL ── */
  #app { display: none; flex-direction: column; min-height: 100vh; }
 
  /* ── HEADER ── */
  .header {
    position: sticky;
    top: 0;
    z-index: 100;
    background: var(--bg);
    border-bottom: 1px solid var(--border);
    padding: 14px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
 
  .header-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 26px;
    font-weight: 700;
    color: var(--gold);
    letter-spacing: 3px;
  }
 
  .header-actions { display: flex; gap: 16px; align-items: center; }
 
  .icon-btn {
    background: none;
    border: none;
    color: var(--white);
    font-size: 20px;
    cursor: pointer;
    position: relative;
    padding: 4px;
  }
 
  .badge {
    position: absolute;
    top: -2px;
    right: -4px;
    background: var(--gold);
    color: #0e0e0e;
    font-size: 9px;
    font-weight: 700;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    display: none;
  }
 
  /* ── BOTTOM NAV ── */
  .bottom-nav {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    background: var(--surface);
    border-top: 1px solid var(--border);
    display: flex;
    z-index: 100;
    padding-bottom: env(safe-area-inset-bottom);
  }
 
  .nav-btn {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    padding: 10px 4px;
    background: none;
    border: none;
    color: var(--gray);
    font-family: 'Montserrat', sans-serif;
    font-size: 9px;
    letter-spacing: 1px;
    text-transform: uppercase;
    cursor: pointer;
    transition: color 0.2s;
  }
 
  .nav-btn.active { color: var(--gold); }
  .nav-btn span:first-child { font-size: 20px; }
 
  /* ── PAGES ── */
  .page { display: none; padding: 16px 16px 90px; animation: fadeIn 0.2s ease; }
  .page.active { display: block; }
 
  @keyframes fadeIn { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }
 
  /* ── HOME PAGE ── */
  .home-banner {
    background: linear-gradient(135deg, #1a1508 0%, #2a1f0a 100%);
    border: 1px solid var(--gold);
    border-radius: 4px;
    padding: 28px 24px;
    margin-bottom: 24px;
    text-align: center;
  }
 
  .home-banner h2 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 32px;
    color: var(--gold);
    margin-bottom: 8px;
  }
 
  .home-banner p { color: var(--gray); font-size: 12px; line-height: 1.6; }
 
  .section-title {
    font-size: 10px;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--gray);
    margin-bottom: 14px;
    margin-top: 8px;
  }
 
  .cat-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 24px;
  }
 
  .cat-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 20px 14px;
    cursor: pointer;
    transition: all 0.2s;
    text-align: center;
  }
 
  .cat-card:active { border-color: var(--gold); background: #1e1a12; }
 
  .cat-icon { font-size: 28px; margin-bottom: 8px; }
  .cat-name { font-size: 12px; font-weight: 500; letter-spacing: 1px; }
 
  /* ── SALES BANNER ── */
  .sale-card {
    background: linear-gradient(135deg, #1a0a0a 0%, #2a1010 100%);
    border: 1px solid #5a2020;
    border-radius: 4px;
    padding: 16px;
    margin-bottom: 10px;
    cursor: pointer;
  }
 
  .sale-badge {
    background: var(--red);
    color: white;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 2px;
    padding: 3px 8px;
    border-radius: 2px;
    display: inline-block;
    margin-bottom: 8px;
  }
 
  .sale-name { font-size: 15px; font-weight: 600; margin-bottom: 4px; }
  .sale-price { color: var(--gold); font-size: 13px; }
  .sale-old { color: var(--gray); text-decoration: line-through; font-size: 12px; margin-right: 8px; }
 
  /* ── CATALOG PAGE ── */
  .back-btn {
    display: flex;
    align-items: center;
    gap: 8px;
    color: var(--gold);
    font-size: 12px;
    letter-spacing: 1px;
    background: none;
    border: none;
    cursor: pointer;
    margin-bottom: 20px;
    padding: 4px 0;
  }
 
  .product-list { display: flex; flex-direction: column; gap: 10px; }
 
  .product-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 16px;
    cursor: pointer;
    transition: all 0.2s;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
 
  .product-card:active { border-color: var(--gold); }
 
  .product-name { font-size: 14px; font-weight: 500; }
  .product-arrow { color: var(--gold); font-size: 18px; }
 
  /* ── PRODUCT DETAIL ── */
  .detail-name {
    font-family: 'Cormorant Garamond', serif;
    font-size: 28px;
    color: var(--gold);
    margin-bottom: 4px;
  }
 
  .detail-cat {
    font-size: 10px;
    letter-spacing: 2px;
    color: var(--gray);
    text-transform: uppercase;
    margin-bottom: 20px;
  }
 
  .price-table {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 20px;
  }
 
  .price-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 16px;
    border-bottom: 1px solid var(--border);
    font-size: 13px;
  }
 
  .price-row:last-child { border-bottom: none; }
  .price-row .size { color: var(--gray); }
  .price-row .price { color: var(--gold); font-weight: 600; }
 
  .detail-actions {
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
 
  .btn-primary {
    background: var(--gold);
    color: #0e0e0e;
    border: none;
    padding: 16px;
    border-radius: 2px;
    font-family: 'Montserrat', sans-serif;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    cursor: pointer;
    transition: all 0.2s;
    width: 100%;
  }
 
  .btn-primary:active { background: var(--gold2); }
 
  .btn-secondary {
    background: var(--card);
    color: var(--white);
    border: 1px solid var(--border);
    padding: 14px;
    border-radius: 2px;
    font-family: 'Montserrat', sans-serif;
    font-size: 12px;
    font-weight: 500;
    letter-spacing: 2px;
    text-transform: uppercase;
    cursor: pointer;
    transition: all 0.2s;
    width: 100%;
  }
 
  .btn-secondary:active { border-color: var(--gold); color: var(--gold); }
 
  .btn-row { display: flex; gap: 10px; }
  .btn-row .btn-secondary { flex: 1; }
 
  /* ── CART PAGE ── */
  .cart-empty {
    text-align: center;
    padding: 60px 20px;
    color: var(--gray);
  }
 
  .cart-empty .empty-icon { font-size: 48px; margin-bottom: 16px; }
  .cart-empty p { font-size: 13px; letter-spacing: 1px; }
 
  .cart-item {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 14px 16px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
 
  .cart-item-name { font-size: 14px; font-weight: 500; }
  .cart-item-cat { font-size: 11px; color: var(--gray); margin-top: 2px; }
 
  .remove-btn {
    background: none;
    border: none;
    color: var(--red);
    font-size: 18px;
    cursor: pointer;
    padding: 4px;
  }
 
  .cart-footer {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 16px;
    margin-bottom: 14px;
  }
 
  .cart-total {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: var(--gray);
    margin-bottom: 4px;
  }
 
  /* ── ORDER FORM ── */
  .form-group { margin-bottom: 16px; }
 
  .form-label {
    display: block;
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--gray);
    margin-bottom: 8px;
  }
 
  .form-input {
    width: 100%;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 2px;
    padding: 14px 16px;
    color: var(--white);
    font-family: 'Montserrat', sans-serif;
    font-size: 14px;
    outline: none;
    transition: border-color 0.2s;
  }
 
  .form-input:focus { border-color: var(--gold); }
 
  /* ── FAVORITES ── */
  .fav-item {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 14px 16px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    cursor: pointer;
  }
 
  /* ── CONTACTS ── */
  .contact-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 20px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 16px;
  }
 
  .contact-icon { font-size: 28px; }
  .contact-title { font-size: 11px; letter-spacing: 2px; color: var(--gray); text-transform: uppercase; margin-bottom: 4px; }
  .contact-value { font-size: 15px; font-weight: 500; color: var(--gold); }
 
  /* ── REVIEWS ── */
  .review-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 16px;
    margin-bottom: 12px;
  }
 
  .review-author { font-size: 12px; font-weight: 600; color: var(--gold); margin-bottom: 6px; }
  .review-stars { color: var(--gold); font-size: 12px; margin-bottom: 8px; }
  .review-text { font-size: 13px; color: var(--white); line-height: 1.6; }
 
  /* ── TOAST ── */
  .toast {
    position: fixed;
    bottom: 80px;
    left: 50%;
    transform: translateX(-50%) translateY(20px);
    background: var(--gold);
    color: #0e0e0e;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 12px 24px;
    border-radius: 2px;
    opacity: 0;
    transition: all 0.3s;
    z-index: 999;
    white-space: nowrap;
  }
 
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
 
  /* ── ORDER SUCCESS ── */
  .success-screen {
    display: none;
    text-align: center;
    padding: 60px 24px;
  }
 
  .success-screen.active { display: block; }
  .success-icon { font-size: 56px; margin-bottom: 20px; }
 
  .success-screen h2 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 28px;
    color: var(--gold);
    margin-bottom: 12px;
  }
 
  .success-screen p { color: var(--gray); font-size: 13px; line-height: 1.7; }
 
  /* scrollbar */
  ::-webkit-scrollbar { width: 4px; }
  ::-webkit-scrollbar-track { background: var(--bg); }
  ::-webkit-scrollbar-thumb { background: var(--border); }
</style>
</head>
<body>
 
<!-- ЯЗЫК -->
<div id="lang-screen">
  <div class="logo-title">CHINAR</div>
  <div class="logo-sub">Furniture Collection</div>
  <div class="lang-label">Выберите язык / Tilni tanlang / Choose language</div>
  <div class="lang-btns">
    <button class="lang-btn" onclick="setLang('ru')">🇷🇺 Русский</button>
    <button class="lang-btn" onclick="setLang('uz')">🇺🇿 O'zbek</button>
    <button class="lang-btn" onclick="setLang('en')">🇬🇧 English</button>
  </div>
</div>
 
<!-- APP -->
<div id="app">
  <div class="header">
    <div class="header-title">CHINAR</div>
    <div class="header-actions">
      <button class="icon-btn" onclick="goPage('fav')">
        ♡
        <div class="badge" id="fav-badge">0</div>
      </button>
      <button class="icon-btn" onclick="goPage('cart')">
        🛒
        <div class="badge" id="cart-badge">0</div>
      </button>
    </div>
  </div>
 
  <!-- HOME -->
  <div class="page active" id="page-home">
    <div class="home-banner">
      <h2 id="banner-title">Добро пожаловать</h2>
      <p id="banner-sub">Премиальная мебель для вашего дома и сада</p>
    </div>
 
    <div class="section-title" id="label-sales">🔥 Акции</div>
    <div id="sales-list"></div>
 
    <div class="section-title" id="label-cats">Категории</div>
    <div class="cat-grid">
      <div class="cat-card" onclick="openCatalog('📦 Комплекты')">
        <div class="cat-icon">📦</div>
        <div class="cat-name" id="cat-sets">Комплекты</div>
      </div>
      <div class="cat-card" onclick="openCatalog('🪑 Стулья')">
        <div class="cat-icon">🪑</div>
        <div class="cat-name" id="cat-chairs">Стулья</div>
      </div>
      <div class="cat-card" onclick="openCatalog('🛋 Диваны')">
        <div class="cat-icon">🛋</div>
        <div class="cat-name" id="cat-sofas">Диваны</div>
      </div>
      <div class="cat-card" onclick="openCatalog('🏖 Шезлонги')">
        <div class="cat-icon">🏖</div>
        <div class="cat-name" id="cat-loungers">Шезлонги</div>
      </div>
      <div class="cat-card" onclick="openCatalog('🪵 Столы')" style="grid-column: span 2">
        <div class="cat-icon">🪵</div>
        <div class="cat-name" id="cat-tables">Столы</div>
      </div>
    </div>
  </div>
 
  <!-- CATALOG -->
  <div class="page" id="page-catalog">
    <button class="back-btn" id="catalog-back">← <span id="back-label">Назад</span></button>
    <div class="section-title" id="catalog-title"></div>
    <div class="product-list" id="product-list"></div>
  </div>
 
  <!-- PRODUCT DETAIL -->
  <div class="page" id="page-detail">
    <button class="back-btn" onclick="goBackFromDetail()">← <span id="back-label2">Назад</span></button>
    <div class="detail-name" id="detail-name"></div>
    <div class="detail-cat" id="detail-cat"></div>
    <div class="price-table" id="price-table"></div>
    <div class="detail-actions">
      <button class="btn-primary" onclick="orderNow()" id="btn-order">📲 Заказать сейчас</button>
      <div class="btn-row">
        <button class="btn-secondary" onclick="addToCart()" id="btn-cart">🛒 В корзину</button>
        <button class="btn-secondary" onclick="addToFav()" id="btn-fav">♡ Избранное</button>
      </div>
    </div>
  </div>
 
  <!-- CART -->
  <div class="page" id="page-cart">
    <div class="section-title" id="label-cart">Корзина</div>
    <div id="cart-content"></div>
  </div>
 
  <!-- ORDER FORM -->
  <div class="page" id="page-order">
    <button class="back-btn" onclick="goPage('cart')">← <span>Назад</span></button>
    <div class="section-title" id="label-order-title">Оформление заказа</div>
    <div class="form-group">
      <label class="form-label" id="label-name">Ваше имя</label>
      <input class="form-input" id="input-name" type="text" placeholder="Введите имя">
    </div>
    <div class="form-group">
      <label class="form-label" id="label-phone">Номер телефона</label>
      <input class="form-input" id="input-phone" type="tel" placeholder="+998 90 000 00 00">
    </div>
    <div class="form-group">
      <label class="form-label" id="label-comment">Комментарий (необязательно)</label>
      <input class="form-input" id="input-comment" type="text" placeholder="Пожелания...">
    </div>
    <div id="order-items-preview" style="margin-bottom:16px"></div>
    <div id="order-success-screen" class="success-screen">
      <div class="success-icon">✅</div>
      <h2 id="success-title">Заказ принят!</h2>
      <p id="success-text">Менеджер свяжется с вами в ближайшее время.</p>
    </div>
    <div id="order-form-btns">
      <button class="btn-primary" onclick="submitOrder()" id="btn-submit-order">Отправить заказ</button>
    </div>
  </div>
 
  <!-- FAVORITES -->
  <div class="page" id="page-fav">
    <div class="section-title" id="label-fav">Избранное</div>
    <div id="fav-content"></div>
  </div>
 
  <!-- CONTACT -->
  <div class="page" id="page-contact">
    <div class="section-title" id="label-contact">Контакт</div>
    <div class="contact-card">
      <div class="contact-icon">📱</div>
      <div>
        <div class="contact-title">Telegram</div>
        <div class="contact-value">@chinar_manager</div>
      </div>
    </div>
    <div class="contact-card">
      <div class="contact-icon">📞</div>
      <div>
        <div class="contact-title" id="label-phone-contact">Телефон</div>
        <div class="contact-value">+998 90 000 00 00</div>
      </div>
    </div>
    <div class="contact-card">
      <div class="contact-icon">🕐</div>
      <div>
        <div class="contact-title" id="label-hours">Часы работы</div>
        <div class="contact-value" id="hours-value">09:00 — 18:00</div>
      </div>
    </div>
 
    <div class="section-title" style="margin-top:24px" id="label-reviews-title">Отзывы</div>
    <div class="review-card">
      <div class="review-author">Алишер Т.</div>
      <div class="review-stars">★★★★★</div>
      <div class="review-text">Отличное качество мебели! Комплект Paris просто шикарный, очень довольны покупкой.</div>
    </div>
    <div class="review-card">
      <div class="review-author">Малика У.</div>
      <div class="review-stars">★★★★★</div>
      <div class="review-text">Быстрая доставка и хорошее обслуживание. Диван Lavantera стоит каждого сума!</div>
    </div>
    <div class="review-card">
      <div class="review-author">Жасур К.</div>
      <div class="review-stars">★★★★☆</div>
      <div class="review-text">Хорошие цены, советую всем. Взяли стулья King 2 — качество на высшем уровне.</div>
    </div>
 
    <div style="margin-top: 16px">
      <div class="form-group">
        <label class="form-label" id="label-write-review">Написать отзыв</label>
        <input class="form-input" id="review-input" type="text" placeholder="Ваш отзыв...">
      </div>
      <button class="btn-primary" onclick="submitReview()" id="btn-review">Отправить отзыв</button>
    </div>
  </div>
 
  <!-- BOTTOM NAV -->
  <div class="bottom-nav">
    <button class="nav-btn active" id="nav-home" onclick="goPage('home')">
      <span>🏠</span><span id="nav-label-home">Главная</span>
    </button>
    <button class="nav-btn" id="nav-catalog" onclick="goPage('catalog-home')">
      <span>📂</span><span id="nav-label-catalog">Каталог</span>
    </button>
    <button class="nav-btn" id="nav-cart" onclick="goPage('cart')">
      <span>🛒</span><span id="nav-label-cart">Корзина</span>
    </button>
    <button class="nav-btn" id="nav-fav" onclick="goPage('fav')">
      <span>♡</span><span id="nav-label-fav">Избранное</span>
    </button>
    <button class="nav-btn" id="nav-contact" onclick="goPage('contact')">
      <span>📞</span><span id="nav-label-contact">Контакт</span>
    </button>
  </div>
</div>
 
<!-- TOAST -->
<div class="toast" id="toast"></div>
 
<script>
// ── DATA ──────────────────────────────────────────────────────────────
 
const CATEGORIES = {
  "📦 Комплекты": {
    "Paris": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"405 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"619 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"855 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1065 $"},
    ],
    "Milano": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"237 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"350 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"367 $"},
      {s:"180x85 cm",  ch:8,  tb:1, p:"460 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"519 $"},
      {s:"220x100 cm", ch:8,  tb:1, p:"534 $"},
      {s:"240x100 cm", ch:8,  tb:1, p:"550 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"645 $"},
      {s:"300x100 cm", ch:10, tb:1, p:"687 $"},
    ],
    "Beatris": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"541 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"823 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"1127 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1405 $"},
    ],
    "Netta Orange": [{s:"—", ch:6, tb:1, p:"1 $"}],
    "Safiya": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"265 $"},
      {s:"120x85 cm",  ch:6,  tb:1, p:"378 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"392 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"409 $"},
      {s:"180x85 cm",  ch:8,  tb:1, p:"516 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"575 $"},
      {s:"220x100 cm", ch:8,  tb:1, p:"590 $"},
      {s:"240x100 cm", ch:8,  tb:1, p:"606 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"717 $"},
      {s:"300x100 cm", ch:10, tb:1, p:"757 $"},
    ],
    "Chanel 1": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"413 $"},
      {s:"120x85 cm",  ch:6,  tb:1, p:"600 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"614 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"631 $"},
      {s:"180x85 cm",  ch:8,  tb:1, p:"812 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"871 $"},
      {s:"220x100 cm", ch:8,  tb:1, p:"886 $"},
      {s:"240x100 cm", ch:10, tb:1, p:"1068 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1085 $"},
      {s:"300x100 cm", ch:12, tb:1, p:"1293 $"},
    ],
    "Chanel 2": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"393 $"},
      {s:"120x85 cm",  ch:6,  tb:1, p:"570 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"584 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"601 $"},
      {s:"180x85 cm",  ch:8,  tb:1, p:"772 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"831 $"},
      {s:"220x100 cm", ch:8,  tb:1, p:"846 $"},
      {s:"240x100 cm", ch:10, tb:1, p:"1018 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1038 $"},
      {s:"300x100 cm", ch:12, tb:1, p:"1214 $"},
    ],
    "Afina Orena": [
      {s:"90 cm",  ch:4,  tb:1, p:"273 $"},
      {s:"120 cm", ch:6,  tb:1, p:"406 $"},
      {s:"140 cm", ch:6,  tb:1, p:"445 $"},
      {s:"160 cm", ch:8,  tb:1, p:"599 $"},
      {s:"180 cm", ch:10, tb:1, p:"737 $"},
    ],
    "Basfor": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"309 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"475 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"663 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"825 $"},
    ],
    "Deco Comfort": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"264 $"},
      {s:"120x85 cm",  ch:4,  tb:1, p:"286 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"392 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"409 $"},
      {s:"180x85 cm",  ch:8,  tb:1, p:"516 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"575 $"},
      {s:"280x100 cm", ch:10, tb:1, p:"738 $"},
    ],
    "Victoria": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"453 $"},
      {s:"120x85 cm",  ch:4,  tb:1, p:"474 $"},
      {s:"140x85 cm",  ch:6,  tb:1, p:"691 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"691 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"892 $"},
      {s:"220x100 cm", ch:8,  tb:1, p:"951 $"},
      {s:"240x100 cm", ch:8,  tb:1, p:"966 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1168 $"},
      {s:"300x100 cm", ch:10, tb:1, p:"1185 $"},
    ],
    "Victoria Orena": [
      {s:"90 cm",  ch:4, tb:1, p:"461 $"},
      {s:"120 cm", ch:4, tb:1, p:"502 $"},
      {s:"140 cm", ch:6, tb:1, p:"727 $"},
      {s:"160 cm", ch:8, tb:1, p:"964 $"},
      {s:"180 cm", ch:8, tb:1, p:"1018 $"},
    ],
    "Safiya Orena": [
      {s:"90 cm",  ch:4,  tb:1, p:"273 $"},
      {s:"120 cm", ch:6,  tb:1, p:"406 $"},
      {s:"140 cm", ch:6,  tb:1, p:"445 $"},
      {s:"160 cm", ch:8,  tb:1, p:"588 $"},
      {s:"180 cm", ch:10, tb:1, p:"734 $"},
    ],
    "Chanel 2 Orena": [
      {s:"90 cm",  ch:4,  tb:1, p:"401 $"},
      {s:"120 cm", ch:6,  tb:1, p:"598 $"},
      {s:"140 cm", ch:6,  tb:1, p:"637 $"},
      {s:"160 cm", ch:8,  tb:1, p:"844 $"},
      {s:"180 cm", ch:10, tb:1, p:"1054 $"},
    ],
    "King 2": [
      {s:"85x85 cm",   ch:4,  tb:1, p:"505 $"},
      {s:"160x85 cm",  ch:6,  tb:1, p:"769 $"},
      {s:"200x100 cm", ch:8,  tb:1, p:"1055 $"},
      {s:"255x100 cm", ch:10, tb:1, p:"1315 $"},
    ],
    "King 2 Orena": [
      {s:"90 cm",  ch:4,  tb:1, p:"513 $"},
      {s:"140 cm", ch:6,  tb:1, p:"805 $"},
      {s:"160 cm", ch:8,  tb:1, p:"1068 $"},
      {s:"180 cm", ch:10, tb:1, p:"1334 $"},
    ],
    "Deco Comfort Orena": [
      {s:"90 cm",  ch:4,  tb:1, p:"229 $"},
      {s:"120 cm", ch:6,  tb:1, p:"340 $"},
      {s:"140 cm", ch:6,  tb:1, p:"379 $"},
      {s:"160 cm", ch:8,  tb:1, p:"500 $"},
      {s:"180 cm", ch:10, tb:1, p:"624 $"},
    ],
    "Madina 1 Orena": [
      {s:"90 cm",  ch:4, tb:1, p:"325 $"},
      {s:"120 cm", ch:6, tb:1, p:"485 $"},
      {s:"140 cm", ch:6, tb:1, p:"519 $"},
      {s:"160 cm", ch:8, tb:1, p:"687 $"},
    ],
  },
  "🪑 Стулья": {
    "Basfor":       [{s:"86x68x67 cm", p:"57 $"}],
    "Deco FM-1001": [{s:"77x62x65 cm", p:"35 $"}],
    "Chanel 1":     [{s:"85x60x73 cm", p:"83 $"}],
    "King 2":       [{s:"105x63x80 cm", p:"106 $"}],
    "Beatriss":     [{s:"110x68x85 cm", p:"115 $"}],
    "Comfort":      [{s:"97x70x75 cm", p:"46 $"}],
    "Afina":        [{s:"86x63x70 cm", p:"46 $"}],
    "Safiya":       [{s:"84x66x70 cm", p:"46 $"}],
    "Madrid":       [{s:"105x64x80 cm", p:"92 $"}],
    "Victoria":     [{s:"92x70x81 cm", p:"93 $"}],
    "Paris":        [{s:"73x73x73 cm", p:"81 $"}],
    "Asia":         [{s:"78x65x60 cm", p:"33 $"}],
  },
  "🛋 Диваны": {
    "Lavantera": [
      {s:"120 cm", p:"246 $"},{s:"140 cm", p:"288 $"},
      {s:"160 cm", p:"329 $"},{s:"180 cm", p:"370 $"},
      {s:"200 cm", p:"411 $"},{s:"220 cm", p:"512 $"},
    ],
    "Afina":    [{s:"140 cm",p:"107 $"},{s:"160 cm",p:"122 $"},{s:"180 cm",p:"137 $"},{s:"200 cm",p:"152 $"},{s:"220 cm",p:"167 $"}],
    "Bosfor":   [{s:"120 cm",p:"101 $"},{s:"140 cm",p:"118 $"},{s:"160 cm",p:"135 $"},{s:"180 cm",p:"152 $"},{s:"200 cm",p:"169 $"},{s:"220 cm",p:"186 $"}],
    "Beatriss": [{s:"120 cm",p:"203 $"},{s:"140 cm",p:"237 $"},{s:"160 cm",p:"271 $"},{s:"180 cm",p:"304 $"},{s:"200 cm",p:"338 $"},{s:"220 cm",p:"372 $"}],
    "Chanel 1": [{s:"120 cm",p:"166 $"},{s:"140 cm",p:"193 $"},{s:"160 cm",p:"221 $"},{s:"180 cm",p:"248 $"},{s:"200 cm",p:"276 $"},{s:"220 cm",p:"304 $"}],
    "Chanel 2": [{s:"120 cm",p:"156 $"},{s:"140 cm",p:"182 $"},{s:"160 cm",p:"209 $"},{s:"180 cm",p:"235 $"},{s:"200 cm",p:"261 $"},{s:"220 cm",p:"287 $"}],
    "Deko Comfort": [{s:"120 cm",p:"91 $"},{s:"140 cm",p:"106 $"},{s:"160 cm",p:"121 $"},{s:"180 cm",p:"136 $"},{s:"200 cm",p:"151 $"},{s:"220 cm",p:"166 $"}],
    "Deko":     [{s:"120 cm",p:"64 $"},{s:"140 cm",p:"74 $"},{s:"160 cm",p:"85 $"},{s:"180 cm",p:"96 $"},{s:"200 cm",p:"106 $"},{s:"220 cm",p:"117 $"}],
    "Victoria": [{s:"120 cm",p:"160 $"},{s:"140 cm",p:"186 $"},{s:"160 cm",p:"213 $"},{s:"180 cm",p:"240 $"},{s:"200 cm",p:"266 $"},{s:"220 cm",p:"293 $"}],
    "Avangard": [{s:"120 cm",p:"194 $"},{s:"140 cm",p:"226 $"},{s:"160 cm",p:"259 $"},{s:"180 cm",p:"291 $"},{s:"200 cm",p:"323 $"},{s:"220 cm",p:"356 $"}],
    "King 2":   [{s:"120 cm",p:"205 $"},{s:"140 cm",p:"239 $"},{s:"160 cm",p:"273 $"},{s:"180 cm",p:"307 $"},{s:"200 cm",p:"341 $"},{s:"220 cm",p:"375 $"}],
    "Madrid":   [{s:"120 cm",p:"184 $"},{s:"140 cm",p:"215 $"},{s:"160 cm",p:"245 $"},{s:"180 cm",p:"276 $"},{s:"200 cm",p:"307 $"},{s:"220 cm",p:"337 $"}],
    "Safiya":   [{s:"120 cm",p:"87 $"},{s:"140 cm",p:"102 $"},{s:"160 cm",p:"116 $"},{s:"180 cm",p:"131 $"},{s:"200 cm",p:"145 $"},{s:"220 cm",p:"160 $"}],
  },
  "🏖 Шезлонги": {
    "Dream":   [{s:"—", p:"156 $"}],
    "Dream 2": [{s:"—", p:"126 $"}],
    "Dream 3": [{s:"—", p:"126 $"}],
  },
  "🪵 Столы": {
    "FM-2010": [{s:"50 cm",p:"69 $"},{s:"60 cm",p:"81 $"}],
    "FM-2001": [
      {s:"85x85 cm",   p:"81 $"},{s:"120x85 cm", p:"102 $"},
      {s:"140x85 cm",  p:"116 $"},{s:"160x85 cm", p:"133 $"},
      {s:"180x85 cm",  p:"148 $"},{s:"200x100 cm",p:"207 $"},
      {s:"220x100 cm", p:"222 $"},{s:"240x100 cm",p:"238 $"},
      {s:"255x100 cm", p:"255 $"},{s:"280x100 cm",p:"278 $"},
      {s:"300x100 cm", p:"317 $"},
    ],
  },
};
 
const SALES_DATA = [
  { name: "Milano", cat: "📦 Комплекты", old: "237 $", new: "190 $", label: "АКЦИЯ" },
  { name: "Dream",  cat: "🏖 Шезлонги",  old: "156 $", new: "120 $", label: "АКЦИЯ" },
];
 
// ── TRANSLATIONS ──────────────────────────────────────────────────────
const T = {
  ru: {
    welcome: "Добро пожаловать", sub: "Премиальная мебель для вашего дома",
    sales: "🔥 Акции", cats: "Категории",
    sets: "Комплекты", chairs: "Стулья", sofas: "Диваны", loungers: "Шезлонги", tables: "Столы",
    back: "Назад", order: "📲 Заказать сейчас", cart: "🛒 В корзину", fav: "♡ Избранное",
    cartPage: "Корзина", favPage: "Избранное", contactPage: "Контакт",
    home: "Главная", catalog: "Каталог",
    orderTitle: "Оформление заказа", name: "Ваше имя", phone: "Номер телефона",
    comment: "Комментарий", submit: "Отправить заказ",
    successTitle: "Заказ принят!", successText: "Менеджер свяжется с вами в ближайшее время.",
    cartEmpty: "Корзина пуста", favEmpty: "Избранное пусто",
    addedCart: "Добавлено в корзину!", addedFav: "Добавлено в избранное!",
    alreadyCart: "Уже в корзине", alreadyFav: "Уже в избранном",
    clearCart: "🗑 Очистить", checkout: "✅ Оформить заказ",
    reviewTitle: "Написать отзыв", reviewBtn: "Отправить отзыв",
    reviewSent: "Спасибо за отзыв!", reviewsTitle: "Отзывы",
    hours: "Часы работы", phoneLabel: "Телефон",
    size: "Размер", chairs_label: "Стулья", table_label: "Стол", price: "Цена",
  },
  uz: {
    welcome: "Xush kelibsiz", sub: "Uyingiz uchun premium mebel",
    sales: "🔥 Aksiyalar", cats: "Kategoriyalar",
    sets: "Komplektlar", chairs: "Stullar", sofas: "Divanlar", loungers: "Shezlonglar", tables: "Stollar",
    back: "Orqaga", order: "📲 Hozir buyurtma", cart: "🛒 Savatga", fav: "♡ Sevimlilar",
    cartPage: "Savat", favPage: "Sevimlilar", contactPage: "Kontakt",
    home: "Bosh sahifa", catalog: "Katalog",
    orderTitle: "Buyurtma rasmiylashtirish", name: "Ismingiz", phone: "Telefon raqam",
    comment: "Izoh", submit: "Buyurtma yuborish",
    successTitle: "Buyurtma qabul qilindi!", successText: "Menejer tez orada siz bilan bog'lanadi.",
    cartEmpty: "Savat bo'sh", favEmpty: "Sevimlilar bo'sh",
    addedCart: "Savatga qo'shildi!", addedFav: "Sevimlilarga qo'shildi!",
    alreadyCart: "Allaqachon savatda", alreadyFav: "Allaqachon sevimlilarda",
    clearCart: "🗑 Tozalash", checkout: "✅ Buyurtma berish",
    reviewTitle: "Sharh yozish", reviewBtn: "Sharh yuborish",
    reviewSent: "Sharh uchun rahmat!", reviewsTitle: "Sharhlar",
    hours: "Ish vaqti", phoneLabel: "Telefon",
    size: "O'lcham", chairs_label: "Stullar", table_label: "Stol", price: "Narx",
  },
  en: {
    welcome: "Welcome", sub: "Premium furniture for your home",
    sales: "🔥 Sales", cats: "Categories",
    sets: "Sets", chairs: "Chairs", sofas: "Sofas", loungers: "Loungers", tables: "Tables",
    back: "Back", order: "📲 Order Now", cart: "🛒 Add to Cart", fav: "♡ Favorite",
    cartPage: "Cart", favPage: "Favorites", contactPage: "Contact",
    home: "Home", catalog: "Catalog",
    orderTitle: "Place Order", name: "Your Name", phone: "Phone Number",
    comment: "Comment", submit: "Submit Order",
    successTitle: "Order Accepted!", successText: "Our manager will contact you shortly.",
    cartEmpty: "Cart is empty", favEmpty: "Favorites is empty",
    addedCart: "Added to cart!", addedFav: "Added to favorites!",
    alreadyCart: "Already in cart", alreadyFav: "Already in favorites",
    clearCart: "🗑 Clear", checkout: "✅ Checkout",
    reviewTitle: "Write a review", reviewBtn: "Submit review",
    reviewSent: "Thanks for your review!", reviewsTitle: "Reviews",
    hours: "Working hours", phoneLabel: "Phone",
    size: "Size", chairs_label: "Chairs", table_label: "Table", price: "Price",
  }
};
 
// ── STATE ─────────────────────────────────────────────────────────────
let lang = 'ru';
let cart = [];
let favs = [];
let currentCat = '';
let currentProduct = '';
let currentPage = 'home';
 
// ── TELEGRAM ──────────────────────────────────────────────────────────
const tg = window.Telegram?.WebApp;
if (tg) { tg.ready(); tg.expand(); }
 
// ── LANGUAGE ──────────────────────────────────────────────────────────
function setLang(l) {
  lang = l;
  document.getElementById('lang-screen').style.display = 'none';
  document.getElementById('app').style.display = 'flex';
  document.getElementById('app').style.flexDirection = 'column';
  applyTranslations();
  renderSales();
  goPage('home');
}
 
function t(key) { return T[lang][key] || key; }
 
function applyTranslations() {
  document.getElementById('banner-title').textContent = t('welcome');
  document.getElementById('banner-sub').textContent = t('sub');
  document.getElementById('label-sales').textContent = t('sales');
  document.getElementById('label-cats').textContent = t('cats');
  document.getElementById('cat-sets').textContent = t('sets');
  document.getElementById('cat-chairs').textContent = t('chairs');
  document.getElementById('cat-sofas').textContent = t('sofas');
  document.getElementById('cat-loungers').textContent = t('loungers');
  document.getElementById('cat-tables').textContent = t('tables');
  document.getElementById('back-label').textContent = t('back');
  document.getElementById('back-label2').textContent = t('back');
  document.getElementById('btn-order').textContent = t('order');
  document.getElementById('btn-cart').textContent = t('cart');
  document.getElementById('btn-fav').textContent = t('fav');
  document.getElementById('label-cart').textContent = t('cartPage');
  document.getElementById('label-fav').textContent = t('favPage');
  document.getElementById('label-contact').textContent = t('contactPage');
  document.getElementById('label-order-title').textContent = t('orderTitle');
  document.getElementById('label-name').textContent = t('name');
  document.getElementById('label-phone').textContent = t('phone');
  document.getElementById('label-comment').textContent = t('comment');
  document.getElementById('btn-submit-order').textContent = t('submit');
  document.getElementById('success-title').textContent = t('successTitle');
  document.getElementById('success-text').textContent = t('successText');
  document.getElementById('label-write-review').textContent = t('reviewTitle');
  document.getElementById('btn-review').textContent = t('reviewBtn');
  document.getElementById('label-reviews-title').textContent = t('reviewsTitle');
  document.getElementById('label-hours').textContent = t('hours');
  document.getElementById('label-phone-contact').textContent = t('phoneLabel');
  document.getElementById('nav-label-home').textContent = t('home');
  document.getElementById('nav-label-catalog').textContent = t('catalog');
  document.getElementById('nav-label-cart').textContent = t('cartPage');
  document.getElementById('nav-label-fav').textContent = t('favPage');
  document.getElementById('nav-label-contact').textContent = t('contactPage');
}
 
// ── NAVIGATION ────────────────────────────────────────────────────────
function goPage(page) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
 
  currentPage = page;
 
  if (page === 'home') {
    document.getElementById('page-home').classList.add('active');
    document.getElementById('nav-home').classList.add('active');
  } else if (page === 'catalog-home') {
    currentCat = '';
    document.getElementById('catalog-title').textContent = t('catalog');
    renderCatalogHome();
    document.getElementById('page-catalog').classList.add('active');
    document.getElementById('nav-catalog').classList.add('active');
  } else if (page === 'catalog') {
    document.getElementById('page-catalog').classList.add('active');
    document.getElementById('nav-catalog').classList.add('active');
  } else if (page === 'detail') {
    document.getElementById('page-detail').classList.add('active');
  } else if (page === 'cart') {
    renderCart();
    document.getElementById('page-cart').classList.add('active');
    document.getElementById('nav-cart').classList.add('active');
  } else if (page === 'order') {
    renderOrderPreview();
    document.getElementById('page-order').classList.add('active');
  } else if (page === 'fav') {
    renderFav();
    document.getElementById('page-fav').classList.add('active');
    document.getElementById('nav-fav').classList.add('active');
  } else if (page === 'contact') {
    document.getElementById('page-contact').classList.add('active');
    document.getElementById('nav-contact').classList.add('active');
  }
 
  window.scrollTo(0, 0);
}
 
// ── CATALOG ───────────────────────────────────────────────────────────
function renderCatalogHome() {
  const list = document.getElementById('product-list');
  list.innerHTML = '';
  document.getElementById('catalog-title').textContent = t('catalog');
  document.getElementById('catalog-back').onclick = () => goPage('home');
 
  const cats = Object.keys(CATEGORIES);
  cats.forEach(cat => {
    const card = document.createElement('div');
    card.className = 'product-card';
    card.innerHTML = `<div class="product-name">${cat}</div><div class="product-arrow">›</div>`;
    card.onclick = () => openCatalog(cat);
    list.appendChild(card);
  });
}
 
function openCatalog(cat) {
  currentCat = cat;
  const data = CATEGORIES[cat];
  const list = document.getElementById('product-list');
  list.innerHTML = '';
  document.getElementById('catalog-title').textContent = cat;
  document.getElementById('catalog-back').onclick = () => { renderCatalogHome(); goPage('catalog'); };
 
  Object.keys(data).forEach(name => {
    const card = document.createElement('div');
    card.className = 'product-card';
    const rows = data[name];
    const minPrice = rows[0].p;
    card.innerHTML = `
      <div>
        <div class="product-name">${name}</div>
        <div style="font-size:11px;color:var(--gold);margin-top:3px">${t('price')}: ${minPrice}${rows.length > 1 ? ' ...' : ''}</div>
      </div>
      <div class="product-arrow">›</div>`;
    card.onclick = () => openProduct(name, cat);
    list.appendChild(card);
  });
 
  goPage('catalog');
}
 
function openProduct(name, cat) {
  currentProduct = name;
  currentCat = cat;
  document.getElementById('detail-name').textContent = name;
  document.getElementById('detail-cat').textContent = cat;
 
  const rows = CATEGORIES[cat][name];
  const table = document.getElementById('price-table');
  table.innerHTML = '';
 
  rows.forEach(row => {
    const div = document.createElement('div');
    div.className = 'price-row';
    let info = `<span class="size">📏 ${row.s}`;
    if (row.ch) info += ` &nbsp;🪑 ${row.ch}`;
    if (row.tb) info += ` &nbsp;🪵 ${row.tb}`;
    info += `</span>`;
    div.innerHTML = `${info}<span class="price">💰 ${row.p}</span>`;
    table.appendChild(div);
  });
 
  goPage('detail');
}
 
function goBackFromDetail() {
  openCatalog(currentCat);
}
 
// ── SALES ─────────────────────────────────────────────────────────────
function renderSales() {
  const el = document.getElementById('sales-list');
  el.innerHTML = '';
  SALES_DATA.forEach(s => {
    const div = document.createElement('div');
    div.className = 'sale-card';
    div.innerHTML = `
      <div class="sale-badge">${s.label}</div>
      <div class="sale-name">${s.name}</div>
      <div class="sale-price"><span class="sale-old">${s.old}</span>${s.new}</div>`;
    div.onclick = () => openProduct(s.name, s.cat);
    el.appendChild(div);
  });
}
 
// ── CART ──────────────────────────────────────────────────────────────
function addToCart() {
  if (cart.includes(currentProduct)) { showToast(t('alreadyCart')); return; }
  cart.push(currentProduct);
  updateBadges();
  showToast(t('addedCart'));
}
 
function renderCart() {
  const el = document.getElementById('cart-content');
  if (cart.length === 0) {
    el.innerHTML = `<div class="cart-empty"><div class="empty-icon">🛒</div><p>${t('cartEmpty')}</p></div>`;
    return;
  }
  let html = '';
  cart.forEach((name, i) => {
    html += `
      <div class="cart-item">
        <div>
          <div class="cart-item-name">${name}</div>
          <div class="cart-item-cat">${getCatForProduct(name)}</div>
        </div>
        <button class="remove-btn" onclick="removeFromCart(${i})">✕</button>
      </div>`;
  });
  html += `
    <div style="display:flex;gap:10px;margin-top:16px">
      <button class="btn-secondary" style="flex:1" onclick="cart=[];updateBadges();renderCart()">${t('clearCart')}</button>
      <button class="btn-primary" style="flex:2" onclick="goPage('order')">${t('checkout')}</button>
    </div>`;
  el.innerHTML = html;
}
 
function removeFromCart(i) {
  cart.splice(i, 1);
  updateBadges();
  renderCart();
}
 
// ── FAVORITES ─────────────────────────────────────────────────────────
function addToFav() {
  if (favs.includes(currentProduct)) { showToast(t('alreadyFav')); return; }
  favs.push(currentProduct);
  updateBadges();
  showToast(t('addedFav'));
}
 
function renderFav() {
  const el = document.getElementById('fav-content');
  if (favs.length === 0) {
    el.innerHTML = `<div class="cart-empty"><div class="empty-icon">♡</div><p>${t('favEmpty')}</p></div>`;
    return;
  }
  let html = '';
  favs.forEach((name, i) => {
    const cat = getCatForProduct(name);
    html += `
      <div class="fav-item" onclick="openProduct('${name}','${cat}')">
        <div>
          <div class="cart-item-name">${name}</div>
          <div class="cart-item-cat">${cat}</div>
        </div>
        <button class="remove-btn" onclick="event.stopPropagation();favs.splice(${i},1);updateBadges();renderFav()">✕</button>
      </div>`;
  });
  html += `<button class="btn-secondary" style="margin-top:8px;width:100%" onclick="favs=[];updateBadges();renderFav()">${t('clearCart')}</button>`;
  el.innerHTML = html;
}
 
// ── ORDER ─────────────────────────────────────────────────────────────
function orderNow() {
  if (!cart.includes(currentProduct)) cart.push(currentProduct);
  updateBadges();
  goPage('order');
}
 
function renderOrderPreview() {
  const el = document.getElementById('order-items-preview');
  if (cart.length === 0) { el.innerHTML = ''; return; }
  el.innerHTML = `
    <div class="cart-footer">
      <div class="section-title" style="margin-bottom:10px">${t('cartPage')}</div>
      ${cart.map(n => `<div class="cart-total"><span>${n}</span><span style="color:var(--gold)">${getCatForProduct(n)}</span></div>`).join('')}
    </div>`;
  document.getElementById('order-success-screen').classList.remove('active');
  document.getElementById('order-form-btns').style.display = 'block';
}
 
function submitOrder() {
  const name = document.getElementById('input-name').value.trim();
  const phone = document.getElementById('input-phone').value.trim();
  if (!name || !phone) { showToast('⚠️ Заполните имя и телефон'); return; }
 
  const orderData = {
    name, phone,
    comment: document.getElementById('input-comment').value,
    items: cart,
    lang
  };
 
  if (tg) {
    tg.sendData(JSON.stringify(orderData));
  }
 
  cart = [];
  updateBadges();
  document.getElementById('order-items-preview').innerHTML = '';
  document.getElementById('order-form-btns').style.display = 'none';
  document.getElementById('order-success-screen').classList.add('active');
}
 
// ── REVIEWS ───────────────────────────────────────────────────────────
function submitReview() {
  const text = document.getElementById('review-input').value.trim();
  if (!text) return;
  showToast(t('reviewSent'));
  document.getElementById('review-input').value = '';
  if (tg) tg.sendData(JSON.stringify({ type: 'review', text, lang }));
}
 
// ── HELPERS ───────────────────────────────────────────────────────────
function getCatForProduct(name) {
  for (const cat of Object.keys(CATEGORIES)) {
    if (CATEGORIES[cat][name]) return cat;
  }
  return '';
}
 
function updateBadges() {
  const cb = document.getElementById('cart-badge');
  const fb = document.getElementById('fav-badge');
  cb.style.display = cart.length ? 'flex' : 'none';
  fb.style.display = favs.length ? 'flex' : 'none';
  cb.textContent = cart.length;
  fb.textContent = favs.length;
}
 
let toastTimer;
function showToast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 2000);
}
</script>
</body>
</html>

/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Monopoly (AGT Bölüm 5). Türkçe ve İngilizce sayfa aynı dosyayı kullanır; dil .agt-monopoly kökünün lang değerinden okunur.
   Tahta verileri, kurallar ve bilgisayar oyuncusunun karar kuralları şu projeden uyarlanmıştır:
   https://github.com/intrepidcoder/monopoly (MIT License, Copyright 2013-2020 Daniel Moyer; lisans metni sayfanın kaynağındadır). */
(function () {
  "use strict";
  var root = document.querySelector(".agt-monopoly");
  if (!root) return;
  var EN = root.lang === "en";
  function t(tr, en) { return EN ? en : tr; }

  /* ---------- tahta: [tam ad, tahtadaki kısa ad, tür/grup, fiyat, kiralar] ---------- */
  var RAIL = 1, UTIL = 2;
  var NAMES = EN ? ["GO", "Mediterranean Avenue", "Community Chest", "Baltic Avenue", "Income Tax", "Reading Railroad", "Oriental Avenue", "Chance", "Vermont Avenue", "Connecticut Avenue", "Jail / Just Visiting", "St. Charles Place", "Electric Company", "States Avenue", "Virginia Avenue", "Pennsylvania Railroad", "St. James Place", "Community Chest", "Tennessee Avenue", "New York Avenue", "Free Parking", "Kentucky Avenue", "Chance", "Indiana Avenue", "Illinois Avenue", "B&O Railroad", "Atlantic Avenue", "Ventnor Avenue", "Water Works", "Marvin Gardens", "Go to Jail", "Pacific Avenue", "North Carolina Avenue", "Community Chest", "Pennsylvania Avenue", "Short Line", "Chance", "Park Place", "Luxury Tax", "Boardwalk"]
    : ["BAŞLA", "Akdeniz Bulvarı", "Kamu Fonu", "Baltık Bulvarı", "Şehir Vergisi", "Reading Demiryolu", "Doğu Bulvarı", "Şans", "Vermont Bulvarı", "Connecticut Bulvarı", "Hapis / Ziyaret", "St. Charles Meydanı", "Elektrik Şirketi", "States Bulvarı", "Virginia Bulvarı", "Pennsylvania Demiryolu", "St. James Meydanı", "Kamu Fonu", "Tennessee Bulvarı", "New York Bulvarı", "Ücretsiz Otopark", "Kentucky Bulvarı", "Şans", "Indiana Bulvarı", "Illinois Bulvarı", "B&O Demiryolu", "Atlantik Bulvarı", "Ventnor Bulvarı", "Su İdaresi", "Marvin Bahçeleri", "Hapse Gir", "Pasifik Bulvarı", "Kuzey Carolina Bulvarı", "Kamu Fonu", "Pennsylvania Bulvarı", "Short Line Demiryolu", "Şans", "Park Meydanı", "Lüks Vergisi", "Sahil Yolu"];
  var SHORT = EN ? ["GO", "Mediter\u00adranean", "Chest", "Baltic", "Income Tax", "Reading", "Oriental", "Chance", "Vermont", "Connec\u00adticut", "", "St. Charles", "Electric", "States", "Virginia", "Pennsyl\u00advania", "St. James", "Chest", "Tennes\u00adsee", "New York", "Free Parking", "Kentucky", "Chance", "Indiana", "Illinois", "B&O", "Atlantic", "Ventnor", "Water Works", "Marvin", "Go to Jail", "Pacific", "North Carolina", "Chest", "Pennsyl\u00advania", "Short Line", "Chance", "Park Place", "Luxury Tax", "Board\u00adwalk"]
    : ["BAŞLA", "Akdeniz", "Kamu Fonu", "Baltık", "Şehir Vergisi", "Reading", "Doğu", "Şans", "Vermont", "Connec\u00adticut", "", "St. Charles", "Elektrik", "States", "Virginia", "Pennsyl\u00advania", "St. James", "Kamu Fonu", "Tennes\u00adsee", "New York", "Otopark", "Kentucky", "Şans", "Indiana", "Illinois", "B&O", "Atlantik", "Ventnor", "Su İdaresi", "Marvin", "Hapse Gir", "Pasifik", "Kuzey Carolina", "Kamu Fonu", "Pennsyl\u00advania", "Short Line", "Şans", "Park", "Lüks Vergisi", "Sahil Yolu"];
  /* sıra: grup (3-10 renkli arsa), fiyat, evsiz kira, 1-4 ev, otel */
  var DATA = {
    1: [3, 60, 2, 10, 30, 90, 160, 250], 3: [3, 60, 4, 20, 60, 180, 320, 450],
    5: [RAIL, 200], 15: [RAIL, 200], 25: [RAIL, 200], 35: [RAIL, 200], 12: [UTIL, 150], 28: [UTIL, 150],
    6: [4, 100, 6, 30, 90, 270, 400, 550], 8: [4, 100, 6, 30, 90, 270, 400, 550], 9: [4, 120, 8, 40, 100, 300, 450, 600],
    11: [5, 140, 10, 50, 150, 450, 625, 750], 13: [5, 140, 10, 50, 150, 450, 625, 750], 14: [5, 160, 12, 60, 180, 500, 700, 900],
    16: [6, 180, 14, 70, 200, 550, 750, 950], 18: [6, 180, 14, 70, 200, 550, 750, 950], 19: [6, 200, 16, 80, 220, 600, 800, 1000],
    21: [7, 220, 18, 90, 250, 700, 875, 1050], 23: [7, 220, 18, 90, 250, 700, 875, 1050], 24: [7, 240, 20, 100, 300, 750, 925, 1100],
    26: [8, 260, 22, 110, 330, 800, 975, 1150], 27: [8, 260, 22, 110, 330, 800, 975, 1150], 29: [8, 280, 24, 120, 360, 850, 1025, 1200],
    31: [9, 300, 26, 130, 390, 900, 1100, 1275], 32: [9, 300, 26, 130, 390, 900, 1100, 1275], 34: [9, 320, 28, 150, 450, 1000, 1200, 1400],
    37: [10, 350, 35, 175, 500, 1100, 1300, 1500], 39: [10, 400, 50, 200, 600, 1400, 1700, 2000]
  };
  var HOUSE_PRICE = { 3: 50, 4: 50, 5: 100, 6: 100, 7: 150, 8: 150, 9: 200, 10: 200 };
  var COLOR = { 1: "#3b4452", 2: "#7b8596", 3: "#8b5a2b", 4: "#8ecae6", 5: "#d84a9b", 6: "#f08c1a", 7: "#d93a32", 8: "#f3cf1d", 9: "#1f9a55", 10: "#1f4fb0" };
  var DARK_INK = { 4: 1, 6: 1, 8: 1 };
  var KIND = { 0: "go", 2: "chest", 17: "chest", 33: "chest", 7: "chance", 22: "chance", 36: "chance", 4: "tax", 38: "tax", 10: "jail", 20: "park", 30: "gojail" };
  var GROUP = {}, STRIP = [];
  var square = NAMES.map(function (name, i) {
    var d = DATA[i];
    if (d) (GROUP[d[0]] = GROUP[d[0]] || []).push(i);
    return { i: i, name: name, group: d ? d[0] : 0, price: d ? d[1] : 0, rents: d ? d.slice(2) : [], houseprice: d ? HOUSE_PRICE[d[0]] || 0 : 0, owner: null, house: 0, mortgage: false };
  });
  [3, 4, 5, 6, 7, 8, 9, 10, 1, 2].forEach(function (g) { STRIP.push(GROUP[g]); });

  /* ---------- kartlar: [metin, etki] ---------- */
  var CHEST = [
    [t("Hapisten ücretsiz çıkış. Bu kartı gerekene kadar saklayabilir ya da takas edebilirsin.", "Get out of jail free. Keep this card until you need it, or trade it."), "keep"],
    [t("Güzellik yarışmasında ikinci oldun. 10 TL al.", "You won second prize in a beauty contest. Collect 10 TL."), "cash", 10],
    [t("Hisse satışından 50 TL kazandın.", "From the sale of stock you get 50 TL."), "cash", 50],
    [t("Hayat sigortanın vadesi doldu. 100 TL al.", "Your life insurance matures. Collect 100 TL."), "cash", 100],
    [t("Gelir vergisi iadesi. 20 TL al.", "Income tax refund. Collect 20 TL."), "cash", 20],
    [t("Tatil fonunun vadesi doldu. 100 TL al.", "Your holiday fund matures. Collect 100 TL."), "cash", 100],
    [t("Sana 100 TL miras kaldı.", "You inherit 100 TL."), "cash", 100],
    [t("25 TL danışmanlık ücreti al.", "Collect a consultancy fee of 25 TL."), "cash", 25],
    [t("100 TL hastane ücreti öde.", "Pay hospital fees of 100 TL."), "cash", -100],
    [t("Bankanın hatası senin lehine. 200 TL al.", "Bank error in your favor. Collect 200 TL."), "cash", 200],
    [t("50 TL okul ücreti öde.", "Pay school fees of 50 TL."), "cash", -50],
    [t("Doktor ücreti: 50 TL öde.", "Doctor's fee. Pay 50 TL."), "cash", -50],
    [t("Bugün doğum günün. Her oyuncudan 10 TL al.", "It is your birthday. Collect 10 TL from every player."), "collect", 10],
    [t("BAŞLA'ya ilerle. 200 TL al.", "Advance to GO. Collect 200 TL."), "go", 0],
    [t("Sokak onarımı: ev başına 40 TL, otel başına 115 TL öde.", "Street repairs: pay 40 TL per house and 115 TL per hotel."), "repair", 40, 115],
    [t("Doğruca hapse gir. BAŞLA'dan geçme, 200 TL alma.", "Go directly to jail. Do not pass GO, do not collect 200 TL."), "jail"]
  ];
  var RAILCARD = [t("En yakın demiryoluna ilerle. Sahibi yoksa satın alabilirsin; varsa kiranın iki katını öde.", "Advance to the nearest railroad. If it is unowned, you may buy it; if owned, pay twice the rent."), "rail"];
  var CHANCE = [
    CHEST[0],
    [t("Mülklerinde onarım yap: her ev için 25 TL, her otel için 100 TL öde.", "Make repairs on your property: pay 25 TL per house and 100 TL per hotel."), "repair", 25, 100],
    [t("Hız cezası: 15 TL öde.", "Speeding fine: pay 15 TL."), "cash", -15],
    [t("Yönetim kurulu başkanı seçildin. Her oyuncuya 50 TL öde.", "You are elected chairman of the board. Pay each player 50 TL."), "payall", 50],
    [t("Üç kare geri git.", "Go back three spaces."), "back", 3],
    [t("En yakın hizmet şirketine ilerle. Sahibi yoksa satın alabilirsin; varsa zarın on katını öde.", "Advance to the nearest utility. If it is unowned, you may buy it; if owned, pay ten times the dice."), "util"],
    [t("Banka sana 50 TL kâr payı ödüyor.", "The bank pays you a dividend of 50 TL."), "cash", 50],
    RAILCARD,
    [t("15 TL yoksulluk vergisi öde.", "Pay a poor tax of 15 TL."), "cash", -15],
    [t("Reading Demiryolu gezisine çık. BAŞLA'dan geçersen 200 TL al.", "Take a trip to Reading Railroad. If you pass GO, collect 200 TL."), "go", 5],
    [t("Sahil Yolu'na ilerle.", "Advance to Boardwalk."), "go", 39],
    [t("Illinois Bulvarı'na ilerle. BAŞLA'dan geçersen 200 TL al.", "Advance to Illinois Avenue. If you pass GO, collect 200 TL."), "go", 24],
    [t("Yapı kredinin vadesi doldu. 150 TL al.", "Your building loan matures. Collect 150 TL."), "cash", 150],
    RAILCARD,
    [t("St. Charles Meydanı'na ilerle. BAŞLA'dan geçersen 200 TL al.", "Advance to St. Charles Place. If you pass GO, collect 200 TL."), "go", 11],
    [t("Doğruca hapse gir. BAŞLA'dan geçme, 200 TL alma.", "Go directly to jail. Do not pass GO, do not collect 200 TL."), "jail"]
  ];

  /* ---------- çizimler (24×24) ---------- */
  var ICON = {
    train: '<path d="M6 3h12a2 2 0 0 1 2 2v9a3 3 0 0 1-3 3l2 3h-3l-1.500-2h-5L8 20H5l2-3a3 3 0 0 1-3-3V5a2 2 0 0 1 2-2zm0 3v5h5V6zm7 0v5h5V6zM8 13a1.300 1.300 0 1 0 0 2.600A1.300 1.300 0 0 0 8 13zm8 0a1.300 1.300 0 1 0 0 2.600 1.300 1.300 0 0 0 0-2.600z" fill-rule="evenodd"/>',
    bulb: '<path d="M12 2a7 7 0 0 0-4 12.700V17h8v-2.300A7 7 0 0 0 12 2zM9 18.500h6V20H9zM10 21h4v1.500h-4z"/>',
    drop: '<path d="M12 2c4 5.500 7 8.800 7 12.500A7 7 0 0 1 5 14.500C5 10.800 8 7.500 12 2z"/>',
    chest: '<path d="M5 5h14a2 2 0 0 1 2 2v4h-7v-1h-4v1H3V7a2 2 0 0 1 2-2zM3 12.500h7V15h4v-2.500h7V19H3z"/>',
    chance: '<path d="M12 2.500c-3.600 0-6 2.200-6.200 5.500h3.400c.1-1.500 1.100-2.500 2.700-2.500 1.500 0 2.600.9 2.600 2.200 0 1.200-.6 1.800-1.900 2.700-1.600 1.100-2.400 2.200-2.300 4.300v.8h3.300v-.6c0-1.300.5-1.800 1.900-2.800 1.500-1.100 2.500-2.400 2.500-4.400 0-3.100-2.500-5.200-6-5.200zM10.100 18h3.700v3.700h-3.700z"/>',
    tax: '<path d="M6 2h12v20l-3-2-3 2-3-2-3 2zm3 5v1.800h6V7zm0 4v1.800h6V11z" fill-rule="evenodd"/>',
    gem: '<path d="M6 4h12l4 6-10 11L2 10zm1.200 2L5 9h3.500zm9.600 0-1.300 3H19zM9.500 9h5L12 5.500zM5.800 11l4.300 5-1.600-5zm12.400 0h-2.700l-1.600 5z" fill-rule="evenodd"/>',
    go: '<path d="M22 9v6H11v5L2 12l9-8v5z"/>',
    park: '<path d="M3 13l2-6h14l2 6v6h-3v-2H6v2H3zm3.800-4L5.700 12h12.600l-1.100-3zM6.500 13.500a1.200 1.200 0 1 0 0 2.400 1.200 1.200 0 0 0 0-2.400zm11 0a1.200 1.200 0 1 0 0 2.400 1.200 1.200 0 0 0 0-2.400z" fill-rule="evenodd"/>',
    jail: '<path d="M3 3h18v18H3zm2.200 2.200v13.600h2V5.200zm4 0v13.600h2V5.200zm4 0v13.600h2V5.200zm4 0v13.600h1.600V5.200z" fill-rule="evenodd"/>',
    gojail: '<path d="M12 2l8 3v6c0 5-3.300 9-8 11-4.700-2-8-6-8-11V5zm-1.200 5v6h2.400V7zm0 7.500V17h2.400v-2.500z" fill-rule="evenodd"/>',
    house: '<path d="M12 3l10 8h-3v10H5V11H2z"/>',
    hotel: '<path d="M4 3h16v18h-6v-5h-4v5H4zm3 3v2.500h3V6zm7 0v2.500h3V6zm-7 5v2.500h3V11zm7 0v2.500h3V11z" fill-rule="evenodd"/>'
  };
  var TOKEN = [
    '<path d="M15 2.5A9.7 9.7 0 1 0 21.500 15 8 8 0 0 1 15 2.500z" fill-rule="evenodd"/>',
    '<path d="M20.500 3C11 3 4 6.500 4 13.500c0 1.600.5 3 1.300 4.100L3 20.500 4.500 22l2.700-2.700c1 .5 2.200.7 3.300.7C18 20 20.500 12 20.500 3z" fill-rule="evenodd"/>',
    '<path d="M3 18.500h18V21H3zM3 6l5 4.500L12 4l4 6.500L21 6l-1.500 11h-15z" fill-rule="evenodd"/>',
    '<path d="M12 2.500l2.900 6.100 6.600.8-4.900 4.600 1.300 6.600L12 17.300l-5.900 3.300 1.300-6.600-4.900-4.600 6.600-.8z"/>',
    '<path d="M12 20.500C5 15.500 3 11.800 3 8.700A4.600 4.600 0 0 1 12 7a4.600 4.600 0 0 1 9 1.700c0 3.100-2 6.800-9 11.800z"/>',
    '<path d="M13.500 2L5 13.500h6L9.500 22 19 10h-6z"/>',
    '<path d="M12 2.500l6 7.500h-3l4 6H13.200v5.500h-2.400V16H5l4-6H6z"/>',
    '<path d="M12 2.500a3.700 3.700 0 0 1 3.600 4.600 3.700 3.700 0 1 1 1.400 7.100A3.700 3.700 0 1 1 12 19a3.700 3.700 0 1 1-5-4.800 3.700 3.700 0 1 1 1.400-7.100A3.700 3.700 0 0 1 12 2.500zm0 6.500a3 3 0 1 0 0 6 3 3 0 0 0 0-6z" fill-rule="evenodd"/>'
  ];
  var PCOLOR = ["#c62f28", "#1f6fd1", "#1b8547", "#b36200", "#7d3fd0", "#0b7c80", "#c2286d", "#5d4a3a"];
  function svg(inner, cls) { return '<svg class="' + (cls || "mp-ico") + '" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + inner + "</svg>"; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; }
  function tl(n) { return String(n).replace("-", "−") + " TL"; }
  function signed(n) { return (n > 0 ? "+" : "−") + Math.abs(n); }
  function chip(p, cls) { return '<span class="mp-chip ' + (cls || "") + '" style="--pc:' + p.color + '">' + svg(TOKEN[p.token]) + "</span>"; }

  /* ---------- oyun durumu ---------- */
  var G = null, STOP = {}, speed = 1;
  function isStreet(s) { return s.group >= 3; }
  function ownsGroup(p, g) { return GROUP[g].every(function (i) { return square[i].owner === p; }); }
  function owned(p) { return [].concat.apply([], STRIP).filter(function (i) { return square[i].owner === p; }); }
  function alive() { return G.players.filter(function (p) { return !p.out; }); }
  function worth(p) {
    return owned(p).reduce(function (sum, i) {
      var s = square[i];
      return sum + (s.mortgage ? s.price / 2 : s.price) + s.house * s.houseprice;
    }, p.money);
  }
  function supply() {
    var h = 32, o = 12;
    square.forEach(function (s) { if (s.house === 5) o--; else h -= s.house; });
    return { house: h, hotel: o };
  }
  function rentOf(s, sum, doubled) {
    if (s.group === RAIL) return 12.5 * Math.pow(2, GROUP[RAIL].filter(function (i) { return square[i].owner === s.owner; }).length) * (doubled ? 2 : 1);
    if (s.group === UTIL) return sum * (doubled || ownsGroup(s.owner, UTIL) ? 10 : 4);
    if (s.house) return s.rents[s.house];
    return s.rents[0] * (ownsGroup(s.owner, s.group) ? 2 : 1);
  }
  function liftPrice(s) { return Math.round(s.price * 0.55); }

  /* ev kuralları: null = yapılabilir, metin = neden yapılamıyor */
  function whyNoBuild(p, i) {
    var s = square[i], g = GROUP[s.group], sup = supply();
    if (!ownsGroup(p, s.group)) return t("Ev kurmak için renk grubunun tamamı gerekir.", "You need the whole color group to build.");
    if (g.some(function (j) { return square[j].mortgage; })) return t("Önce gruptaki ipotekleri kaldır.", "Lift the mortgages in this group first.");
    if (s.house === 5) return t("Burada otel var.", "There is already a hotel here.");
    if (g.some(function (j) { return square[j].house < s.house; })) return t("Evler dengeli kurulur: önce gruptaki diğer arsalara ev kur.", "Build evenly: add a house to the other streets of the group first.");
    if (s.house < 4 ? !sup.house : !sup.hotel) return t("Bankada ev ya da otel kalmadı.", "The bank has run out of houses or hotels.");
    if (p.money < s.houseprice) return t("Paran yetmiyor.", "You do not have enough money.");
    return null;
  }
  function whyNoSell(p, i) {
    var s = square[i];
    if (!s.house) return t("Burada ev yok.", "There is no house here.");
    if (GROUP[s.group].some(function (j) { return square[j].house > s.house; })) return t("Önce gruptaki daha çok evli arsadan sat.", "Sell from the street with more houses first.");
    if (s.house === 5 && supply().house < 4) return t("Oteli bozmak için bankada 4 ev yok.", "The bank does not have 4 houses to break up the hotel.");
    return null;
  }
  function whyNoMortgage(p, i) {
    var s = square[i];
    if (s.mortgage) return p.money < liftPrice(s) ? t("Paran yetmiyor.", "You do not have enough money.") : null;
    if (isStreet(s) && GROUP[s.group].some(function (j) { return square[j].house; })) return t("Önce gruptaki evleri sat.", "Sell the houses in this group first.");
    return null;
  }
  function build(p, i) {
    var s = square[i];
    s.house++;
    pay(p, -s.houseprice);
    log(p, (s.house === 5 ? t("Otel: ", "Hotel: ") : t("Ev: ", "House: ")) + s.name + ", " + tl(s.houseprice));
  }
  function sell(p, i) {
    var s = square[i];
    log(p, (s.house === 5 ? t("Otel satışı: ", "Hotel sold: ") : t("Ev satışı: ", "House sold: ")) + s.name + ", +" + tl(s.houseprice / 2));
    s.house--;
    pay(p, s.houseprice / 2);
  }
  function mortgage(p, i) {
    var s = square[i];
    if (s.mortgage) {
      s.mortgage = false;
      pay(p, -liftPrice(s));
      log(p, t("İpotek kaldırıldı: ", "Mortgage lifted: ") + s.name + ", " + tl(liftPrice(s)));
    } else {
      s.mortgage = true;
      pay(p, s.price / 2);
      log(p, t("İpotek: ", "Mortgaged: ") + s.name + ", +" + tl(s.price / 2));
    }
  }

  /* ---------- bilgisayar oyuncusunun kuralları ---------- */
  function aiBuys(p, i) { return p.money > square[i].price + 50; }
  function aiBid(p, i, high) {
    var bid = high + Math.round(Math.random() * 20 + 10);
    if (p.money < bid + 50 || bid > square[i].price * 1.5) return -1;
    return bid;
  }
  function aiAnswer(o) {
    var value = o.money + 10 * (o.giveCards - o.takeCards);
    o.give.forEach(function (i) { value += square[i].price * (square[i].mortgage ? 0.5 : 1); });
    o.take.forEach(function (i) { value -= square[i].price * (square[i].mortgage ? 0.5 : 1); });
    if (value > 25) return { ok: true };
    var money = 25 - value + o.money;
    if (value >= -50 && o.from.money > money && o.to.money >= -money) return { money: money };
    return { ok: false };
  }
  function aiBuild(p) {
    for (var i = 0; i < 40; i++) {
      var s = square[i], least = null;
      if (s.owner !== p || !isStreet(s) || !ownsGroup(p, s.group)) continue;
      GROUP[s.group].slice().reverse().forEach(function (j) { if (!least || square[j].house < least.house) least = square[j]; });
      if (p.money > least.houseprice + 100 && !whyNoBuild(p, least.i)) build(p, least.i);
    }
    for (i = 39; i >= 0; i--) if (square[i].owner === p && square[i].mortgage && p.money > square[i].price) mortgage(p, i);
  }
  function aiPayDebt(p) {
    for (var i = 39; i >= 0 && p.money < 0; i--) if (square[i].owner === p && !square[i].mortgage && !square[i].house) mortgage(p, i);
  }
  function aiOffer(p) {
    if (p.offered) return null;
    var rail = GROUP[RAIL].filter(function (i) { return square[i].owner && square[i].owner !== p; })[0];
    var mine = GROUP[UTIL].filter(function (i) { return square[i].owner === p; });
    if (rail === undefined || mine.length !== 1) return null;
    p.offered = true;
    return { from: p, to: square[rail].owner, money: 0, give: mine, take: [rail], giveCards: 0, takeCards: 0 };
  }

  /* ---------- ekran ---------- */
  var body = root.querySelector(".agt-oyun__body");
  body.innerHTML = '<div class="mp-layout"><div class="mp-board" role="group" aria-label="' + t("Oyun tahtası", "Game board") + '"><div class="mp-hub"><div class="mp-turn" aria-live="polite"></div><div class="mp-dice" role="img"><span class="mp-die"></span><span class="mp-die"></span></div></div><div class="mp-tokens" aria-hidden="true"></div></div>' +
    '<div class="mp-act"><div class="mp-card"></div><div class="mp-talk"><div class="mp-msg" aria-live="polite"></div><div class="mp-extra"></div><div class="mp-btns"></div></div></div>' +
    '<div class="mp-side"><div class="mp-players"></div><div class="mp-tabs" role="tablist"><button type="button" role="tab" id="mp-tab-props" aria-controls="mp-props">' + t("Mülkler", "Properties") + '</button><button type="button" role="tab" id="mp-tab-log" aria-controls="mp-olay">' + t("Olaylar", "Events") + '</button></div><div class="mp-pane" id="mp-props" role="tabpanel" aria-labelledby="mp-tab-props"></div><div class="mp-pane" id="mp-olay" role="tabpanel" aria-labelledby="mp-tab-log" tabindex="0" hidden></div></div></div><div class="mp-over" hidden></div>';
  function q(s) { return body.querySelector(s); }
  var boardEl = q(".mp-board"), tokensEl = q(".mp-tokens"), turnEl = q(".mp-turn"), diceEl = q(".mp-dice"), cardEl = q(".mp-card"), msgEl = q(".mp-msg"), extraEl = q(".mp-extra"), btnsEl = q(".mp-btns"), playersEl = q(".mp-players"), propsEl = q("#mp-props"), logEl = q("#mp-olay"), overEl = q(".mp-over");
  var countSel = root.querySelector("#mp-count"), speedSel = root.querySelector("#mp-speed");

  function place(i) {
    if (i <= 10) return { side: "b", r: 11, c: 11 - i };
    if (i <= 20) return { side: "l", r: 21 - i, c: 1 };
    if (i <= 30) return { side: "t", r: 1, c: i - 19 };
    return { side: "r", r: i - 29, c: 11 };
  }
  function cellIcon(i) {
    var s = square[i];
    if (s.group === RAIL) return "train";
    if (i === 12) return "bulb";
    if (i === 28) return "drop";
    if (i === 38) return "gem";
    return KIND[i];
  }
  var cells = square.map(function (s, i) {
    var at = place(i), corner = i % 10 === 0, b = el("button", "mp-cell is-" + at.side + (corner ? " is-corner" : "") + (KIND[i] ? " k-" + KIND[i] : ""));
    b.type = "button";
    b.tabIndex = i ? -1 : 0;
    b.style.gridArea = at.r + " / " + at.c;
    var ic = cellIcon(i), h = "";
    if (isStreet(s)) h += '<span class="mp-band" style="background:' + COLOR[s.group] + '"></span>';
    if (i === 10) h += '<span class="mp-cellin">' + svg(ICON.jail) + "<b>" + t("Hapis", "Jail") + "</b></span><em>" + t("Ziyaret", "Visiting") + "</em>";
    else h += '<span class="mp-in"><b>' + esc(SHORT[i]) + "</b><span>" + (ic ? svg(ICON[ic]) : "") + (s.price ? "<i>" + s.price + "</i>" : i === 4 ? "<i>−200</i>" : i === 38 ? "<i>−100</i>" : "") + "</span></span>";
    b.innerHTML = h + '<span class="mp-own"></span>';
    b.addEventListener("mouseenter", function () { peek(i); });
    b.addEventListener("mouseleave", function () { peek(null); });
    b.addEventListener("focus", function () { cells.forEach(function (c) { c.tabIndex = -1; }); b.tabIndex = 0; if (b.matches(":focus-visible")) peek(i); });
    b.addEventListener("blur", function () { peek(null); });
    b.addEventListener("click", function () { showCard(i); if (s.owner) { G.view = s.owner; G.pick = i; tab("props"); renderProps(); } });
    boardEl.insertBefore(b, tokensEl);
    return b;
  });
  boardEl.addEventListener("keydown", function (e) {
    var k = cells.indexOf(document.activeElement), step = { ArrowLeft: 1, ArrowDown: -1, ArrowRight: -1, ArrowUp: 1 }[e.key];
    if (k < 0 || !step) return;
    e.preventDefault();
    cells[(k + step + 40) % 40].focus();
  });

  /* kart: üstüne gelinen alan geçici, gelinen alan kalıcı gösterilir */
  var shown = 0, cardHtml = null;
  function deed(i) {
    var s = square[i], h, row = function (a, b, on) { return '<div class="mp-row' + (on ? " is-on" : "") + '"><span>' + a + "</span><b>" + b + "</b></div>"; };
    if (!s.price) {
      var info = { go: t("Üzerinden her geçişte 200 TL maaş alırsın.", "Collect a salary of 200 TL each time you pass."), chest: t("Desteden bir kart çekilir.", "A card is drawn from the deck."), chance: t("Desteden bir kart çekilir.", "A card is drawn from the deck."), tax: i === 4 ? t("Bankaya 200 TL ödenir.", "Pay 200 TL to the bank.") : t("Bankaya 100 TL ödenir.", "Pay 100 TL to the bank."), jail: t("Buraya zarla gelen yalnızca ziyaretçidir. Hapisten çift atarak, 50 TL ödeyerek ya da kartla çıkılır.", "If you land here, you are just visiting. You leave jail by rolling a double, paying 50 TL or using a card."), park: t("Dinlenme alanı: ödeme yok.", "A rest stop: nothing to pay."), gojail: t("Buraya gelen doğruca hapse girer; BAŞLA'dan geçmiş sayılmaz.", "Go directly to jail without passing GO.") }[KIND[i]];
      return '<div class="mp-plain k-' + KIND[i] + '">' + svg(ICON[cellIcon(i)]) + "<h3>" + esc(s.name) + "</h3><p>" + info + "</p></div>";
    }
    h = '<h3 style="background:' + COLOR[s.group] + ";color:" + (DARK_INK[s.group] ? "#111" : "#fff") + '">' + (isStreet(s) ? "" : svg(ICON[cellIcon(i)])) + "<span>" + esc(s.name) + "</span></h3>";
    if (isStreet(s)) {
      var full = s.owner && ownsGroup(s.owner, s.group) && !s.house;
      h += row(t("Kira", "Rent"), s.rents[0], s.owner && !s.house && !full && !s.mortgage) + row(t("Grup tamam", "Full group"), s.rents[0] * 2, full && !s.mortgage);
      for (var k = 1; k <= 4; k++) h += row(t(k + " ev", k + (k > 1 ? " houses" : " house")), s.rents[k], s.house === k);
      h += row(t("Otel", "Hotel"), s.rents[5], s.house === 5) + '<div class="mp-small">' + row(t("Ev fiyatı", "House price"), s.houseprice) + row(t("İpotek", "Mortgage"), s.price / 2) + "</div>";
    } else if (s.group === RAIL) {
      var n = s.owner ? GROUP[RAIL].filter(function (j) { return square[j].owner === s.owner; }).length : 0;
      [25, 50, 100, 200].forEach(function (r, k) { h += row(t(k ? k + 1 + " demiryolu" : "Kira", k ? k + 1 + " railroads" : "Rent"), r, n === k + 1 && !s.mortgage); });
      h += '<div class="mp-small">' + row(t("İpotek", "Mortgage"), s.price / 2) + "</div>";
    } else {
      var two = s.owner && ownsGroup(s.owner, UTIL);
      h += row(t("1 şirket", "1 utility"), t("zar × 4", "dice × 4"), s.owner && !two && !s.mortgage) + row(t("2 şirket", "2 utilities"), t("zar × 10", "dice × 10"), two && !s.mortgage) + '<div class="mp-small">' + row(t("İpotek", "Mortgage"), s.price / 2) + "</div>";
    }
    return h + '<p class="mp-foot">' + (s.owner ? chip(s.owner) + "<span>" + esc(s.owner.name) + (s.mortgage ? " · " + t("ipotekli", "mortgaged") : "") + "</span>" : "<span>" + t("Sahibi yok", "Unowned") + "</span><b>" + tl(s.price) + "</b>") + "</p>";
  }
  function peek(i) {
    cells.forEach(function (c, k) { c.classList.toggle("is-peek", k === i); });
    cardEl.classList.toggle("is-event", i === null && !!cardHtml);
    cardEl.innerHTML = i === null ? cardHtml || deed(shown) : deed(i);
  }
  function showCard(i) { shown = i; cardHtml = null; peek(null); }
  function showEvent(kind, text) {
    cardHtml = '<div class="mp-plain mp-draw k-' + kind + '">' + svg(ICON[kind]) + "<h3>" + (kind === "chest" ? t("Kamu Fonu", "Community Chest") : t("Şans", "Chance")) + "</h3><p>" + esc(text) + "</p></div>";
    peek(null);
  }

  function say(title, text) { msgEl.innerHTML = "<strong>" + esc(title) + "</strong>" + (text ? "<p>" + esc(text) + "</p>" : ""); }
  function log(p, text) {
    var d = el("div", "mp-line", (p ? chip(p) : "") + "<span>" + esc(text) + "</span>");
    logEl.insertBefore(d, logEl.firstChild);
    while (logEl.childNodes.length > 200) logEl.removeChild(logEl.lastChild);
  }
  function tab(name) {
    ["props", "log"].forEach(function (n) {
      var on = n === name, b = q("#mp-tab-" + n);
      b.setAttribute("aria-selected", String(on));
      b.tabIndex = on ? 0 : -1;
      (n === "props" ? propsEl : logEl).hidden = !on;
    });
  }
  ["props", "log"].forEach(function (n, k) {
    var b = q("#mp-tab-" + n);
    b.addEventListener("click", function () { tab(n); });
    b.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft" || e.key === "ArrowRight") { var o = ["log", "props"][k]; tab(o); q("#mp-tab-" + o).focus(); } });
  });

  function renderPlayers() {
    playersEl.className = "mp-players" + (G.players.length > 5 ? " is-many" : "");
    playersEl.innerHTML = "";
    G.players.forEach(function (p) {
      var b = el("button", "mp-player" + (p === G.turn && !G.over ? " is-turn" : "") + (p.out ? " is-out" : "") + (p === G.view ? " is-view" : ""));
      b.type = "button";
      b.style.setProperty("--pc", p.color);
      b.title = t("Mülklerini göster", "Show properties");
      var strip = STRIP.map(function (g) { return "<span>" + g.map(function (i) { var s = square[i]; return "<i" + (s.owner === p ? ' class="on' + (s.mortgage ? " mort" : "") + '" style="--gc:' + COLOR[s.group] + '"' : "") + "></i>"; }).join("") + "</span>"; }).join("");
      b.innerHTML = chip(p) + '<span class="mp-pname">' + esc(p.name) + (p.jail ? " <small>" + t("hapiste", "in jail") + "</small>" : "") + '</span><span class="mp-money">' + (p.out ? t("iflas", "bankrupt") : tl(p.money)) + '</span><span class="mp-strip" aria-hidden="true">' + strip + "</span>";
      if (p.delta) b.appendChild(el("span", "mp-delta" + (p.delta < 0 ? " is-minus" : ""), signed(p.delta)));
      b.addEventListener("click", function () { G.view = p; G.pick = null; tab("props"); renderPlayers(); renderProps(); });
      playersEl.appendChild(b);
    });
  }
  /* para değişince satırda kısa süre +200 / −50 görünür */
  function pay(p, amount) {
    if (!amount) return;
    p.money += amount;
    p.delta = (p.delta || 0) + amount;
    clearTimeout(p.timer);
    p.timer = setTimeout(function () { p.delta = 0; if (G && G.players.indexOf(p) >= 0) renderPlayers(); }, 1500);
    refresh();
  }

  function renderProps() {
    var p = G.view, list = owned(p), mine = G.ask && G.ask.p === p, h = "";
    propsEl.innerHTML = "";
    var head = el("div", "mp-phead", "<b>" + esc(p.name) + "</b><span>" + t("Toplam varlık ", "Net worth ") + tl(worth(p)) + "</span>");
    propsEl.appendChild(head);
    if (!list.length && !p.cards.length) h = '<p class="mp-empty">' + t("Henüz mülk yok.", "No properties yet.") + "</p>";
    var ul = el("div", "mp-list", h);
    list.forEach(function (i) {
      var s = square[i], b = el("button", "mp-prop" + (G.pick === i ? " is-on" : "") + (s.mortgage ? " is-mort" : ""));
      b.type = "button";
      b.setAttribute("aria-pressed", String(G.pick === i));
      b.innerHTML = '<i style="background:' + COLOR[s.group] + '"></i><span>' + esc(s.name) + "</span>" + (s.house === 5 ? svg(ICON.hotel, "mp-ico is-hotel") : s.house ? '<b class="mp-houses">' + new Array(s.house + 1).join(svg(ICON.house, "mp-ico is-house")) + "</b>" : s.mortgage ? "<small>" + t("ipotekli", "mortgaged") + "</small>" : isStreet(s) && ownsGroup(p, s.group) ? "<small>" + t("grup tamam", "full group") + "</small>" : "");
      b.addEventListener("click", function () { G.pick = G.pick === i ? null : i; showCard(i); renderProps(); });
      ul.appendChild(b);
      if (G.pick === i && mine) ul.appendChild(tools(p, i));
    });
    p.cards.forEach(function () { ul.appendChild(el("div", "mp-prop is-card", svg(ICON.jail) + "<span>" + t("Hapisten ücretsiz çıkış kartı", "Get out of jail free card") + "</span>")); });
    propsEl.appendChild(ul);
  }
  function tools(p, i) {
    var s = square[i], box = el("div", "mp-tools"), why = "";
    function add(label, reason, fn) {
      var b = el("button", "", label);
      b.type = "button";
      b.disabled = !!reason;
      if (reason && !why) why = reason;
      b.addEventListener("click", function () { fn(p, i); refresh(); });
      box.appendChild(b);
    }
    if (isStreet(s) && s.house < 5 && !s.mortgage) add((s.house === 4 ? t("Otel al ", "Buy hotel ") : t("Ev al ", "Buy house ")) + s.houseprice, whyNoBuild(p, i), build);
    if (s.house) add((s.house === 5 ? t("Otel sat +", "Sell hotel +") : t("Ev sat +", "Sell house +")) + s.houseprice / 2, whyNoSell(p, i), sell);
    else add(s.mortgage ? t("İpoteği kaldır ", "Lift mortgage ") + liftPrice(s) : t("İpotek et +", "Mortgage +") + s.price / 2, whyNoMortgage(p, i), mortgage);
    if (why) box.appendChild(el("p", "", esc(why)));
    return box;
  }

  function renderBoard() {
    square.forEach(function (s, i) {
      var c = cells[i], o = s.owner;
      c.classList.toggle("is-owned", !!o);
      c.classList.toggle("is-mort", s.mortgage);
      c.classList.toggle("is-here", !G.over && G.turn.pos === i);
      c.style.setProperty("--pc", o ? o.color : "transparent");
      var band = c.querySelector(".mp-band");
      if (band) band.innerHTML = s.house === 5 ? svg(ICON.hotel, "mp-ico is-hotel") : new Array(s.house + 1).join(svg(ICON.house, "mp-ico is-house"));
      c.setAttribute("aria-label", s.name + (o ? ", " + t("sahibi ", "owned by ") + o.name : s.price ? ", " + tl(s.price) : "") + (s.mortgage ? ", " + t("ipotekli", "mortgaged") : "") + (s.house === 5 ? ", " + t("otel", "hotel") : s.house ? ", " + s.house + t(" ev", " house(s)") : ""));
    });
  }
  function renderTokens() {
    var spots = {};
    G.players.forEach(function (p) {
      var e = p.el;
      if (!e) { e = p.el = el("span", "mp-token", svg(TOKEN[p.token])); e.style.setProperty("--pc", p.color); tokensEl.appendChild(e); }
      e.hidden = p.out;
      e.classList.toggle("is-turn", p === G.turn);
      if (p.out) return;
      var key = p.jail ? "J" : p.pos;
      (spots[key] = spots[key] || []).push(p);
    });
    var size = parseFloat(getComputedStyle(tokensEl).getPropertyValue("--tk")) || 18;
    Object.keys(spots).forEach(function (key) {
      var i = key === "J" ? 10 : +key, c = cells[i], n = spots[key].length, side = place(i).side;
      var x = c.offsetLeft, y = c.offsetTop, w = c.offsetWidth, h = c.offsetHeight, cols = n > 4 ? 3 : 2;
      if (key === "J") { x += w * 0.34; w *= 0.66; h *= 0.66; } else if (i === 10) { y += h * 0.5; h *= 0.5; cols = 4; }
      else if (side === "b" && !c.classList.contains("is-corner")) { y += 10; h -= 10; }
      spots[key].forEach(function (p, k) {
        var gap = Math.min(size, (w - size) / Math.max(1, Math.min(n, cols) - 1)), rows = Math.ceil(n / cols), inRow = Math.min(cols, n - Math.floor(k / cols) * cols);
        var px = x + w / 2 - size / 2 + (k % cols - (inRow - 1) / 2) * gap, py = y + h / 2 - size / 2 + (Math.floor(k / cols) - (rows - 1) / 2) * Math.min(size, h / rows) + (i % 10 ? h * 0.16 : 0);
        p.el.style.transform = "translate(" + px + "px," + py + "px)";
      });
    });
  }
  var PIPS = { 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8] };
  function dice(a, b) {
    [a, b].forEach(function (v, k) {
      var h = "";
      for (var j = 0; j < 9; j++) h += "<i" + (v && PIPS[v].indexOf(j) >= 0 ? ' class="on"' : "") + "></i>";
      diceEl.children[k].innerHTML = h;
    });
    diceEl.classList.toggle("is-empty", !a);
    diceEl.setAttribute("aria-label", a ? t("Zar: ", "Dice: ") + a + " + " + b : t("Zar atılmadı", "Dice not rolled"));
  }
  function renderTurn() {
    var p = G.turn;
    turnEl.innerHTML = chip(p, "is-big") + "<div><b>" + (G.over ? t("Oyun bitti", "Game over") : p.human && G.humans === 1 ? t("Sıra sende", "Your turn") : esc(p.name)) + "</b><small>" + (G.limit ? t("Tur ", "Round ") + Math.min(G.round, G.limit) + " / " + G.limit : t("Tur ", "Round ") + G.round) + "</small></div>";
  }
  function refresh() { renderBoard(); renderTokens(); renderTurn(); renderPlayers(); renderProps(); renderAsk(); if (!cardHtml) peek(null); }

  /* ---------- bekleme ve sorular ---------- */
  function wait(ms) { var g = G; return new Promise(function (ok, no) { setTimeout(function () { if (g === G) ok(); else no(STOP); }, ms * speed); }); }
  function ask(p, make) {
    var g = G;
    return new Promise(function (ok, no) {
      g.ask = { p: p, make: make, done: function (v) { g.ask = null; btnsEl.innerHTML = ""; if (g === G) ok(v); else no(STOP); } };
      if (p.human && G.view !== p) { G.view = p; G.pick = null; }
      renderPlayers();
      renderProps();
      renderAsk(true);
    });
  }
  function renderAsk(focus) {
    var a = G.ask;
    if (!a) return;
    var had = btnsEl.contains(document.activeElement);
    btnsEl.innerHTML = "";
    a.make().forEach(function (d) {
      if (!d) return;
      var b = el("button", d.main ? "is-primary" : "", esc(d.label));
      b.type = "button";
      b.disabled = !!d.off;
      b.addEventListener("click", function () { if (d.run) d.run(); else a.done(d.id); });
      btnsEl.appendChild(b);
    });
    var first = btnsEl.querySelector("button:not(:disabled)");
    if (first && (focus || had) && !root.querySelector(".mp-over:not([hidden])") && !document.querySelector("dialog[open]")) first.focus({ preventScroll: true });
  }
  function tradeButton(p) { return { label: t("Takas öner", "Offer a trade"), run: function () { openTrade(p); }, off: alive().length < 2 }; }

  /* ---------- hareket ---------- */
  var calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  async function walk(p, steps, dir) {
    for (var k = 0; k < steps; k++) {
      p.pos = (p.pos + dir + 40) % 40;
      if (p.pos === 0 && dir > 0) { pay(p, 200); log(p, t("BAŞLA'dan geçti, +200 TL", "Passed GO, +200 TL")); }
      renderTokens();
      if (!calm) await wait(steps > 12 ? 60 : 130);
    }
    renderBoard();
  }
  function roll() { G.dice = [1 + Math.floor(Math.random() * 6), 1 + Math.floor(Math.random() * 6)]; return G.dice; }
  async function rollDice(p) {
    if (!calm) {
      diceEl.classList.add("is-rolling");
      for (var k = 0; k < 6; k++) { dice(1 + Math.floor(Math.random() * 6), 1 + Math.floor(Math.random() * 6)); await wait(70); }
      diceEl.classList.remove("is-rolling");
    }
    var d = roll();
    dice(d[0], d[1]);
    log(p, t("Zar ", "Rolled ") + d[0] + " + " + d[1] + " = " + (d[0] + d[1]) + (d[0] === d[1] ? t(", çift", ", a double") : ""));
    return d;
  }
  async function toJail(p) {
    p.jail = true;
    p.jailTurns = 0;
    p.pos = 10;
    log(p, t("Hapse girdi", "Went to jail"));
    refresh();
    showCard(10);
    say(t("Hapis", "Jail"), p.human ? t("Hapse girdin. Turun burada bitiyor.", "You are in jail. Your turn ends here.") : t("Hapse girdi.", "Went to jail."));
    await wait(700);
  }

  /* ---------- ödeme ve iflas ---------- */
  async function charge(p, amount, to) {
    pay(p, -amount);
    if (to) pay(to, amount);
    if (p.money >= 0) return true;
    if (!p.human) aiPayDebt(p);
    else {
      say(t("Borcun var", "You are in debt"), t("Mülklerini ipotek ederek, ev satarak ya da takasla parayı tamamla. Tamamlayamazsan iflas edersin.", "Raise the money by mortgaging properties, selling houses or trading. If you cannot, you are bankrupt."));
      tab("props");
      var v = await ask(p, function () {
        return [{ label: p.money < 0 ? tl(-p.money) + t(" eksik", " short") : t("Borcu kapat", "Pay the debt"), id: "ok", main: true, off: p.money < 0 }, tradeButton(p), { label: t("İflas et", "Declare bankruptcy"), id: "out", off: p.money >= 0 }];
      });
      if (v === "ok") return true;
    }
    if (p.money >= 0) return true;
    await bankrupt(p, to);
    return false;
  }
  async function bankrupt(p, to) {
    log(p, t("İflas etti", "Went bankrupt"));
    say(p.name, to ? t("İflas etti. Varlıkları şu oyuncuya geçti: ", "Went bankrupt. All assets go to ") + to.name + "." : t("İflas etti. Mülkleri açık artırmaya çıkıyor.", "Went bankrupt. The properties go to auction."));
    var list = owned(p);
    list.forEach(function (i) { var s = square[i]; if (s.house) { p.money += s.house * s.houseprice / 2; s.house = 0; } });
    if (to) pay(to, p.money);
    p.out = true;
    p.money = 0;
    p.outRound = G.round;
    if (to) { to.cards = to.cards.concat(p.cards); list.forEach(function (i) { square[i].owner = to; }); }
    else { p.cards.forEach(function (d) { G.deck[d].push(0); }); list.forEach(function (i) { square[i].owner = null; square[i].mortgage = false; }); }
    p.cards = [];
    refresh();
    await wait(1200);
    if (!to && alive().length > 1) for (var k = 0; k < list.length; k++) await auction(list[k]);
    if (to) {
      var fee = 0;
      list.forEach(function (i) { if (square[i].mortgage) fee += Math.round(square[i].price * 0.1); });
      if (fee && alive().length > 1) { log(to, t("Devralınan ipoteklerin faizi, ", "Interest on inherited mortgages, ") + tl(fee)); await charge(to, fee, null); }
    }
  }

  /* ---------- açık artırma ---------- */
  async function auction(i) {
    var s = square[i], high = 0, best = null, still = 0, lines = [];
    var list = alive(), k = list.findIndex(function (p) { return G.players.indexOf(p) > G.players.indexOf(G.turn); });
    if (k < 0) k = 0;
    var inn = list.slice();
    showCard(i);
    function draw(cur) {
      say(t("Açık artırma", "Auction"), "");
      extraEl.innerHTML = '<div class="mp-high"><small>' + t("En yüksek teklif", "Highest bid") + "</small><b>" + (best ? tl(high) : "—") + "</b><span>" + (best ? esc(best.name) : t("Henüz teklif yok", "No bids yet")) + '</span></div><div class="mp-bidders">' + list.map(function (p) { return '<span class="' + (inn.indexOf(p) < 0 ? "is-gone" : p === cur ? "is-now" : "") + '" title="' + esc(p.name) + '">' + chip(p) + "</span>"; }).join("") + '</div><div class="mp-bidlog">' + lines.slice(-2).map(function (x) { return "<div>" + esc(x) + "</div>"; }).join("") + "</div>";
    }
    log(null, t("Açık artırma: ", "Auction: ") + s.name);
    while (inn.length) {
      if (still >= inn.length || (best && inn.length === 1 && inn[0] === best)) break;
      var p = list[k];
      k = (k + 1) % list.length;
      if (inn.indexOf(p) < 0) continue;
      if (p === best) break;
      draw(p);
      if (p.human) {
        var bid = await humanBid(p, high, draw);
        if (bid > 0) { high = bid; best = p; still = 0; lines.push(p.name + ": " + tl(bid)); }
        else if (bid === 0) { still++; lines.push(p.name + ": " + t("pas", "pass")); }
        else { inn.splice(inn.indexOf(p), 1); lines.push(p.name + ": " + t("çekildi", "left")); }
      } else {
        await wait(480);
        var b = aiBid(p, i, high);
        if (b < 0) { inn.splice(inn.indexOf(p), 1); lines.push(p.name + ": " + t("çekildi", "left")); }
        else { high = b; best = p; still = 0; lines.push(p.name + ": " + tl(b)); }
      }
      draw(null);
    }
    extraEl.innerHTML = "";
    if (best) {
      s.owner = best;
      pay(best, -high);
      log(best, t("Artırmayı kazandı: ", "Won the auction: ") + s.name + ", " + tl(high));
      say(t("Satıldı", "Sold"), s.name + ": " + best.name + ", " + tl(high) + ".");
    } else {
      log(null, t("Teklif gelmedi: ", "No bids: ") + s.name);
      say(t("Satılmadı", "Not sold"), t("Kimse teklif vermedi. Mülk bankada kaldı.", "Nobody made a bid. The property stays with the bank."));
    }
    refresh();
    showCard(i);
    await wait(1100);
  }
  function humanBid(p, high) {
    var min = high + 1, box = el("div", "mp-bid");
    box.innerHTML = '<input aria-label="' + t("Teklifin", "Your bid") + '" type="number" inputmode="numeric" min="' + min + '" step="1" value="' + Math.min(p.money, high + 10) + '"><div class="mp-quick">' + [10, 20, 50].map(function (n) { return '<button type="button" data-n="' + n + '">+' + n + "</button>"; }).join("") + '</div><p class="mp-err" role="alert"></p>';
    extraEl.appendChild(box);
    var inp = box.querySelector("input"), err = box.querySelector(".mp-err"), settle;
    box.querySelector(".mp-quick").addEventListener("click", function (e) {
      var n = e.target.getAttribute("data-n");
      if (n) inp.value = Math.min(p.money, high + +n);
    });
    function send() {
      var v = Math.floor(Number(inp.value));
      if (!(v >= min)) { err.textContent = t("En az ", "At least ") + tl(min) + "."; return; }
      if (v > p.money) { err.textContent = t("En çok ", "At most ") + tl(p.money) + "."; return; }
      settle(v);
    }
    inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); send(); } });
    var got = ask(p, function () {
      return [{ label: t("Teklif ver", "Place bid"), main: true, off: p.money < min, run: send }, { label: t("Pas", "Pass"), id: 0 }, { label: t("Çekil", "Leave"), id: -1 }];
    });
    settle = G.ask.done;
    return got;
  }

  /* ---------- gelinen alan ---------- */
  function arrived(p, i) { return p.human ? t("Geldiğin alan: ", "You landed on ") + square[i].name : square[i].name; }
  async function land(p, doubled) {
    var i = p.pos, s = square[i], you = p.human;
    showCard(i);
    refresh();
    if (s.price && !s.owner) {
      if (!you) {
        if (aiBuys(p, i)) { buy(p, i, s.price); say(s.name, p.name + ": " + t("satın aldı, ", "bought it for ") + tl(s.price) + "."); await wait(900); }
        else { say(s.name, p.name + ": " + t("almadı. Mülk açık artırmaya çıkıyor.", "did not buy it. The property goes to auction.")); await wait(900); await auction(i); }
        return true;
      }
      say(s.name, t("Sahibi yok. Satın almazsan açık artırmaya çıkar.", "Unowned. If you do not buy it, it goes to auction."));
      var v = await ask(p, function () {
        return [{ label: p.money >= s.price ? t("Satın al · ", "Buy · ") + tl(s.price) : tl(s.price - p.money) + t(" eksik", " short"), id: "buy", main: true, off: p.money < s.price }, { label: t("Açık artırma", "Auction"), id: "auction" }, tradeButton(p)];
      });
      if (v === "buy") { buy(p, i, s.price); say(s.name, t("Artık senin.", "It is yours now.")); await wait(350); }
      else await auction(i);
      return true;
    }
    if (s.price) {
      if (s.owner === p) say(s.name, you ? t("Kendi mülkün.", "Your own property.") : t("Kendi mülkü.", "Its own property."));
      else if (s.mortgage) say(s.name, t("Mülk ipotekli; kira ödenmez.", "The property is mortgaged; no rent."));
      else {
        var rent = rentOf(s, G.dice[0] + G.dice[1], doubled), to = s.owner;
        log(p, t("Kira: ", "Rent: ") + tl(rent) + " → " + to.name);
        say(s.name, t("Kira: ", "Rent: ") + tl(rent) + ". " + t("Alan: ", "Paid to ") + to.name + ".");
        if (!await charge(p, rent, to)) return false;
      }
      await wait(you ? 250 : 900);
      return true;
    }
    var k = KIND[i];
    if (k === "tax") {
      var tax = i === 4 ? 200 : 100;
      log(p, s.name + ": −" + tl(tax));
      say(s.name, tl(tax) + t(" bankaya ödendi.", " paid to the bank."));
      if (!await charge(p, tax, null)) return false;
    } else if (k === "gojail") { say(s.name, ""); await wait(500); await toJail(p); return true; }
    else if (k === "chance" || k === "chest") return draw(p, k);
    else say(arrived(p, i), k === "go" ? "" : k === "jail" ? t("Yalnızca ziyaret.", "Just visiting.") : t("Ödeme yok.", "Nothing to pay."));
    await wait(you ? 250 : 700);
    return true;
  }
  function buy(p, i, price) {
    square[i].owner = p;
    if (p.human) { G.view = p; G.pick = i; }
    pay(p, -price);
    log(p, t("Satın aldı: ", "Bought ") + square[i].name + ", " + tl(price));
  }
  async function draw(p, kind) {
    var deck = G.deck[kind], n = deck.shift(), c = (kind === "chest" ? CHEST : CHANCE)[n], text = c[0], fx = c[1], a = c[2], ok = true;
    if (fx !== "keep") deck.push(n);
    showEvent(kind, text);
    log(p, (kind === "chest" ? t("Kamu Fonu: ", "Community Chest: ") : t("Şans: ", "Chance: ")) + text);
    if (p.human) { say(t("Kart çektin", "You drew a card"), ""); await ask(p, function () { return [{ label: t("Tamam", "OK"), id: 1, main: true }]; }); }
    else { say(p.name, t("Kart çekti.", "Drew a card.")); await wait(1700); }
    if (fx === "keep") { p.cards.push(kind); refresh(); }
    else if (fx === "cash") { if (a > 0) pay(p, a); else ok = await charge(p, -a, null); }
    else if (fx === "collect") alive().forEach(function (o) { if (o !== p) { var m = Math.min(a, o.money); pay(o, -m); pay(p, m); } });
    else if (fx === "payall") { var os = alive().filter(function (o) { return o !== p; }); for (var j = 0; j < os.length && ok; j++) ok = await charge(p, a, os[j]); }
    else if (fx === "repair") {
      var cost = owned(p).reduce(function (sum, i) { var h = square[i].house; return sum + (h === 5 ? c[3] : h * a); }, 0);
      if (cost) ok = await charge(p, cost, null);
      say(t("Onarım", "Repairs"), cost ? tl(cost) + "." : t("Evin olmadığı için ödeme yok.", "No houses, nothing to pay."));
    } else if (fx === "jail") { await toJail(p); return true; }
    else if (fx === "back") { await walk(p, a, -1); return land(p); }
    else {
      var target = fx === "go" ? a : (fx === "rail" ? [5, 15, 25, 35] : [12, 28]).filter(function (i) { return i > p.pos; })[0];
      if (target === undefined) target = fx === "rail" ? 5 : 12;
      await walk(p, (target - p.pos + 40) % 40 || 40, 1);
      return land(p, fx !== "go");
    }
    await wait(p.human ? 200 : 500);
    return ok;
  }

  /* ---------- tur ---------- */
  async function turn(p) {
    var doubles = 0, again = true, d;
    G.turn = p;
    if (G.humans > 1 && p.human) { G.view = p; G.pick = null; }
    dice(0, 0);
    showCard(p.pos);
    refresh();
    if (!p.human) { aiBuild(p); say(p.name, t("Sıra bilgisayarda.", "The computer is playing.")); await wait(450); }
    while (again) {
      again = false;
      if (p.jail) {
        var out = await jailTurn(p);
        if (out === "bankrupt") return;
        if (out === "stay") { await endTurn(p); return; }
        if (out === "moved") {
          if (!await land(p) || p.out) return;
          await endTurn(p);
          return;
        }
      } else if (p.human) {
        say(doubles ? t("Çift attın", "You rolled a double") : G.humans > 1 ? t("Sıra: ", "Turn: ") + p.name : t("Sıra sende", "Your turn"), doubles ? t("Bir kez daha at.", "Roll again.") : t("Zarı at ya da önce mülklerini yönet.", "Roll the dice, or manage your properties first."));
        await ask(p, function () { return [{ label: doubles ? t("Tekrar at", "Roll again") : t("Zar at", "Roll dice"), id: 1, main: true }, tradeButton(p)]; });
      }
      d = await rollDice(p);
      if (d[0] === d[1]) {
        doubles++;
        if (doubles === 3) { say(t("Üçüncü çift", "Third double"), t("Üst üste üç çift atan hapse girer.", "Three doubles in a row send you to jail.")); await wait(900); await toJail(p); break; }
        again = true;
      }
      say(p.human ? t("Zar: ", "Dice: ") + (d[0] + d[1]) : p.name, p.human ? "" : t("Zar: ", "Dice: ") + (d[0] + d[1]));
      await wait(250);
      await walk(p, d[0] + d[1], 1);
      if (!await land(p) || p.out) return;
      if (p.jail) again = false;
    }
    if (!p.human) {
      var o = aiOffer(p);
      if (o) await receiveOffer(o);
    }
    await endTurn(p);
  }
  async function endTurn(p) {
    if (!p.human) { await wait(300); return; }
    await ask(p, function () { return [{ label: t("Turu bitir", "End turn"), id: 1, main: true }, tradeButton(p)]; });
  }
  async function jailTurn(p) {
    showCard(10);
    var how = "roll";
    if (p.human) {
      say(t("Hapistesin", "You are in jail"), p.jailTurns === 2 ? t("Üçüncü tur: çift gelmezse 50 TL ödersin.", "Third turn: without a double you pay 50 TL.") : t("Çift atarsan çıkarsın.", "Roll a double to get out."));
      how = await ask(p, function () {
        return [{ label: t("Zar at", "Roll dice"), id: "roll", main: true }, { label: t("50 TL öde ve çık", "Pay 50 TL and leave"), id: "pay", off: p.money < 50 }, p.cards.length ? { label: t("Kartı kullan", "Use the card"), id: "card" } : null, tradeButton(p)];
      });
    } else {
      say(p.name, t("Hapiste.", "In jail."));
      await wait(500);
      if (p.cards.length && p.jailTurns === 2) how = "card";
    }
    if (how !== "roll") {
      p.jail = false;
      if (how === "card") { G.deck[p.cards.shift()].push(0); log(p, t("Kartla hapisten çıktı", "Left jail with a card")); }
      else { log(p, t("50 TL ödeyip hapisten çıktı", "Paid 50 TL and left jail")); pay(p, -50); }
      refresh();
      return "free";
    }
    var d = await rollDice(p);
    p.jailTurns++;
    if (d[0] !== d[1] && p.jailTurns < 3) {
      say(p.human ? t("Çift gelmedi", "No double") : p.name, p.human ? t("Bu tur hapistesin.", "You stay in jail this turn.") : t("Çift gelmedi, hapiste kaldı.", "No double, stays in jail."));
      await wait(p.human ? 200 : 800);
      return "stay";
    }
    p.jail = false;
    if (d[0] !== d[1]) { log(p, t("Üçüncü tur: 50 TL ödeyip çıktı", "Third turn: paid 50 TL and left")); if (!await charge(p, 50, null)) return "bankrupt"; }
    else log(p, t("Çift atıp hapisten çıktı", "Rolled a double and left jail"));
    refresh();
    await walk(p, d[0] + d[1], 1);
    return "moved";
  }

  /* ---------- takas ---------- */
  function legalInTrade(i) { var s = square[i]; return !isStreet(s) || GROUP[s.group].every(function (j) { return !square[j].house; }); }
  function doTrade(o) {
    o.give.forEach(function (i) { square[i].owner = o.to; });
    o.take.forEach(function (i) { square[i].owner = o.from; });
    for (var k = 0; k < o.giveCards; k++) o.to.cards.push(o.from.cards.shift());
    for (k = 0; k < o.takeCards; k++) o.from.cards.push(o.to.cards.shift());
    pay(o.from, -o.money);
    pay(o.to, o.money);
    var names = function (list, money, cards) { return list.map(function (i) { return square[i].name; }).concat(money > 0 ? [tl(money)] : [], cards ? [t("hapis kartı", "jail card")] : []).join(", ") || "—"; };
    log(o.from, t("Takas: ", "Trade: ") + names(o.give, o.money, o.giveCards) + " ↔ " + names(o.take, -o.money, o.takeCards) + " (" + o.to.name + ")");
    refresh();
  }
  function column(p, side, picks, title) {
    var h = '<div class="mp-col"><h4>' + chip(p) + "<span>" + title + "</span><small>" + tl(p.money) + '</small></h4><label class="mp-cash"><span>' + t("Para", "Money") + '</span><input type="number" inputmode="numeric" min="0" step="1" value="0" data-cash="' + side + '"></label><div class="mp-picks">';
    var list = owned(p).filter(legalInTrade);
    list.forEach(function (i) {
      var s = square[i];
      h += '<label><input type="checkbox" data-side="' + side + '" value="' + i + '"' + (picks.indexOf(i) >= 0 ? " checked" : "") + '><i style="background:' + COLOR[s.group] + '"></i><span>' + esc(s.name) + "</span><small>" + (s.mortgage ? t("ipotekli", "mortgaged") : s.price) + "</small></label>";
    });
    p.cards.forEach(function (c, k) { h += '<label><input type="checkbox" data-card="' + side + '" value="' + k + '">' + svg(ICON.jail) + "<span>" + t("Hapisten çıkış kartı", "Jail card") + "</span></label>"; });
    if (!list.length && !p.cards.length) h += "<p>" + t("Takas edecek mülk yok.", "No property to trade.") + "</p>";
    return h + "</div></div>";
  }
  function closeOver() { overEl.hidden = true; overEl.innerHTML = ""; q(".mp-layout").inert = false; renderAsk(true); }
  function openOver(html, label) {
    overEl.innerHTML = '<div class="mp-sheet" role="dialog" aria-modal="true" aria-label="' + label + '">' + html + "</div>";
    overEl.hidden = false;
    q(".mp-layout").inert = true;
    return overEl.firstChild;
  }
  function openTrade(p, partner, picks) {
    var others = alive().filter(function (o) { return o !== p; });
    partner = partner || (G.view !== p && others.indexOf(G.view) >= 0 ? G.view : others[0]);
    var who = others.length > 1 ? '<label class="mp-who">' + t("Kiminle?", "With whom?") + " <select>" + others.map(function (o) { return '<option value="' + G.players.indexOf(o) + '"' + (o === partner ? " selected" : "") + ">" + esc(o.name) + "</option>"; }).join("") + "</select></label>" : "";
    var box = openOver('<div class="mp-shead"><h3>' + t("Takas", "Trade") + "</h3>" + who + '</div><div class="mp-cols">' + column(p, "give", picks || [], t("Verdiklerin", "You give")) + column(partner, "take", [], t("Aldıkların · ", "You get · ") + esc(partner.name)) + '</div><p class="mp-note" role="status"></p><div class="mp-sbtns"></div>', t("Takas", "Trade"));
    var note = box.querySelector(".mp-note"), foot = box.querySelector(".mp-sbtns");
    if (who) box.querySelector(".mp-who select").addEventListener("change", function () { openTrade(p, G.players[+this.value], read().give); });
    function cash(side) { return Math.max(0, Math.floor(Number(box.querySelector('[data-cash="' + side + '"]').value) || 0)); }
    function read() {
      var get = function (side) { return Array.prototype.map.call(box.querySelectorAll('[data-side="' + side + '"]:checked'), function (x) { return +x.value; }); };
      return { from: p, to: partner, money: cash("give") - cash("take"), give: get("give"), take: get("take"), giveCards: box.querySelectorAll('[data-card="give"]:checked').length, takeCards: box.querySelectorAll('[data-card="take"]:checked').length };
    }
    function buttons(list) {
      foot.innerHTML = "";
      list.forEach(function (d) { var b = el("button", d[2] ? "is-primary" : "", d[0]); b.type = "button"; b.addEventListener("click", d[1]); foot.appendChild(b); });
    }
    var leave = [t("Kapat", "Close"), closeOver];
    function lock(on) { box.querySelectorAll("input, select").forEach(function (x) { x.disabled = on; }); }
    function normal(text) { lock(false); note.textContent = text || t("Vereceğin ve alacağın mülkleri işaretle, istersen para ekle.", "Tick the properties you give and get, and add money if you like."); buttons([[t("Teklif et", "Make the offer"), send, true], leave]); }
    function send() {
      var o = read();
      if (!o.give.length && !o.take.length && !o.giveCards && !o.takeCards) return normal(t("En az bir mülk seçmelisin.", "Choose at least one property."));
      if (o.money > p.money || -o.money > partner.money) return normal((o.money > 0 ? p : partner).name + ": " + t("bu kadar parası yok.", "does not have that much money."));
      if (partner.human) {
        lock(true);
        note.textContent = partner.name + ": " + t("teklifi kabul ediyor musun?", "do you accept this offer?");
        buttons([[t("Kabul et", "Accept"), function () { doTrade(o); closeOver(); }, true], [t("Reddet", "Reject"), function () { normal(t("Teklif reddedildi.", "The offer was rejected.")); }]]);
        return;
      }
      var a = aiAnswer(o);
      if (a.ok) { doTrade(o); lock(true); note.textContent = partner.name + ": " + t("teklifi kabul etti.", "accepted the offer."); buttons([[t("Tamam", "OK"), closeOver, true]]); }
      else if (a.money !== undefined) {
        o.money = a.money;
        box.querySelector('[data-cash="give"]').value = Math.max(0, a.money);
        box.querySelector('[data-cash="take"]').value = Math.max(0, -a.money);
        lock(true);
        note.textContent = partner.name + ": " + (a.money >= 0 ? t("karşı teklif, senden " + tl(a.money) + " istiyor.", "counteroffer, asks you for " + tl(a.money) + ".") : t("karşı teklif, sana " + tl(-a.money) + " veriyor.", "counteroffer, gives you " + tl(-a.money) + "."));
        buttons([[t("Kabul et", "Accept"), function () { doTrade(o); closeOver(); }, true], [t("Değiştir", "Change"), function () { normal(); }], leave]);
      } else normal(partner.name + ": " + t("teklifi reddetti.", "rejected the offer."));
      foot.querySelector("button").focus({ preventScroll: true });
    }
    normal();
    foot.querySelector("button").focus({ preventScroll: true });
  }
  /* bilgisayarın teklifi: insan yanıtlar, başka bir bilgisayar kendi kuralıyla yanıtlar */
  async function receiveOffer(o) {
    var text = square[o.give[0]].name + " ↔ " + square[o.take[0]].name;
    if (!o.to.human) {
      log(o.from, t("Takas teklifi: ", "Trade offer: ") + text + " (" + o.to.name + ")");
      if (aiAnswer(o).ok) doTrade(o); else log(o.to, t("Teklifi reddetti", "Rejected the offer"));
      return;
    }
    showCard(o.give[0]);
    say(t("Takas teklifi", "Trade offer"), o.from.name + ": " + t(square[o.give[0]].name + " karşılığında " + square[o.take[0]].name + " istiyor.", "offers " + square[o.give[0]].name + " for your " + square[o.take[0]].name + "."));
    var v = await ask(o.to, function () { return [{ label: t("Kabul et", "Accept"), id: 1, main: true }, { label: t("Reddet", "Reject"), id: 0 }]; });
    if (v) doTrade(o); else log(o.to, t("Teklifi reddetti", "Rejected the offer"));
  }

  /* ---------- yeni oyun ve bitiş ---------- */
  var setup = { count: 4, limit: 30, rows: null };
  function defaults(k) { return { name: k ? t("Bilgisayar ", "Computer ") + k : t("Sen", "You"), human: !k }; }
  function shuffled(n) {
    var a = [], j, x;
    for (var i = 0; i < n; i++) a.push(i);
    for (i = n - 1; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); x = a[i]; a[i] = a[j]; a[j] = x; }
    return a;
  }
  async function newGame(rows) {
    if (G) { G.players.forEach(function (p) { clearTimeout(p.timer); }); }
    square.forEach(function (s) { s.owner = null; s.house = 0; s.mortgage = false; });
    tokensEl.innerHTML = "";
    logEl.innerHTML = "";
    extraEl.innerHTML = "";
    btnsEl.innerHTML = "";
    setup.rows = rows;
    setup.count = rows.length;
    countSel.value = rows.length;
    var g = G = { players: rows.map(function (r, k) { return { name: r.name, human: r.human, color: PCOLOR[k], token: k, money: 1500, pos: 0, jail: false, jailTurns: 0, cards: [], out: false, offered: false }; }), round: 1, limit: setup.limit, dice: [1, 1], deck: { chest: shuffled(16), chance: shuffled(16) }, ask: null, pick: null, over: false };
    g.humans = rows.filter(function (r) { return r.human; }).length;
    g.view = g.players.filter(function (p) { return p.human; })[0] || g.players[0];
    var k = Math.floor(Math.random() * rows.length), first = k;
    g.turn = g.players[k];
    tab("log");
    if (!overEl.hidden) closeOver();
    try {
      while (true) {
        if (!g.players[k].out) await turn(g.players[k]);
        if (alive().length < 2 || (g.humans && !alive().some(function (p) { return p.human; }))) break;
        k = (k + 1) % g.players.length;
        if (k === first) { if (g.limit && g.round >= g.limit) break; g.round++; }
      }
      finish();
    } catch (e) { if (e !== STOP) throw e; }
  }
  function finish() {
    G.over = true;
    G.ask = null;
    btnsEl.innerHTML = "";
    var rank = G.players.slice().sort(function (a, b) { return (b.out ? b.outRound - 1e6 : worth(b)) - (a.out ? a.outRound - 1e6 : worth(a)) || b.money - a.money; }), w = rank[0];
    refresh();
    say(t("Oyun bitti", "Game over"), t("Kazanan: ", "Winner: ") + w.name + ".");
    var box = openOver('<div class="mp-end">' + chip(w, "is-huge") + "<h3>" + (w.human && G.humans === 1 ? t("Kazandın!", "You won!") : t("Kazanan: ", "Winner: ") + esc(w.name)) + "</h3><p>" + (G.limit && G.round >= G.limit && alive().length > 1 ? t(G.limit + " tur bitti. Sıralama toplam varlığa, eşitlikte nakde göre.", G.limit + " rounds are over. Players are ranked by net worth, then by cash.") : t("Oyun " + G.round + ". turda bitti.", "The game ended in round " + G.round + ".")) + "</p><table><thead><tr><th></th><th>" + t("Oyuncu", "Player") + "</th><th>" + t("Nakit", "Cash") + "</th><th>" + t("Mülk", "Properties") + "</th><th>" + t("Toplam", "Total") + "</th></tr></thead><tbody>" + rank.map(function (p, i) { return "<tr><td>" + (i + 1) + "</td><td>" + chip(p) + " " + esc(p.name) + "</td><td>" + (p.out ? "—" : p.money) + "</td><td>" + (p.out ? "—" : owned(p).length) + "</td><td>" + (p.out ? t("iflas", "bankrupt") : worth(p)) + "</td></tr>"; }).join("") + '</tbody></table><div class="mp-sbtns"><button type="button" class="is-primary">' + t("Yeniden oyna", "Play again") + '</button><button type="button">' + t("Tahtaya bak", "View the board") + "</button></div></div>", t("Oyun bitti", "Game over"));
    var b = box.querySelectorAll(".mp-sbtns button");
    b[0].addEventListener("click", function () { newGame(setup.rows); });
    b[1].addEventListener("click", closeOver);
    b[0].focus({ preventScroll: true });
  }
  function openSetup(count) {
    var rows = [];
    for (var k = 0; k < count; k++) rows.push((setup.rows && setup.rows[k]) || defaults(k));
    var box = openOver('<div class="mp-shead"><h3>' + t("Yeni oyun", "New game") + '</h3></div><div class="mp-rows">' + rows.map(function (r, k) {
      return '<div class="mp-srow"><span class="mp-chip" style="--pc:' + PCOLOR[k] + '">' + svg(TOKEN[k]) + '</span><input type="text" maxlength="16" value="' + esc(r.name) + '" aria-label="' + t("Oyuncu " + (k + 1) + " adı", "Name of player " + (k + 1)) + '"><div class="mp-seg" role="group"><button type="button" aria-pressed="' + r.human + '">' + t("İnsan", "Human") + '</button><button type="button" aria-pressed="' + !r.human + '">' + t("Bilgisayar", "Computer") + "</button></div></div>";
    }).join("") + '</div><label class="mp-limit"><span>' + t("Oyun ne zaman bitsin?", "When does the game end?") + "</span><select>" + [15, 30, 60, 0].map(function (n) { return '<option value="' + n + '"' + (n === setup.limit ? " selected" : "") + ">" + (n ? t(n + " tur sonunda", "After " + n + " rounds") : t("Tek oyuncu kalınca", "When one player is left")) + "</option>"; }).join("") + '</select></label><div class="mp-sbtns"><button type="button" class="is-primary">' + t("Oyunu başlat", "Start the game") + '</button><button type="button">' + t("Vazgeç", "Cancel") + "</button></div>", t("Yeni oyun", "New game"));
    var list = box.querySelectorAll(".mp-srow");
    list.forEach(function (r, k) {
      var b = r.querySelectorAll(".mp-seg button"), name = r.querySelector("input");
      b.forEach(function (x, j) {
        x.addEventListener("click", function () {
          b[0].setAttribute("aria-pressed", String(!j));
          b[1].setAttribute("aria-pressed", String(!!j));
          var bot = t("Bilgisayar ", "Computer ") + (k || 1), man = k ? t("Oyuncu ", "Player ") + (k + 1) : t("Sen", "You");
          if (name.value === bot || name.value === man) name.value = j ? bot : man;
        });
      });
    });
    var foot = box.querySelectorAll(".mp-sbtns button");
    foot[0].addEventListener("click", function () {
      setup.limit = +box.querySelector(".mp-limit select").value;
      newGame(Array.prototype.map.call(list, function (r, k) { return { name: r.querySelector("input").value.trim() || defaults(k).name, human: r.querySelector(".mp-seg button").getAttribute("aria-pressed") === "true" }; }));
    });
    foot[1].addEventListener("click", function () { countSel.value = G.players.length; closeOver(); });
    foot[0].focus({ preventScroll: true });
  }
  overEl.addEventListener("keydown", function (e) {
    if (e.key !== "Escape" || document.fullscreenElement) return;
    var b = overEl.querySelectorAll(".mp-sbtns button");
    if (b.length > 1) b[b.length - 1].click();
  });
  countSel.addEventListener("change", function () {
    var n = +countSel.value;
    /* oyun ilerlemişse kaybetmeden önce sorulur */
    if (G.round > 1 && !G.over) { openSetup(n); return; }
    var rows = [];
    for (var k = 0; k < n; k++) rows.push((setup.rows && setup.rows[k]) || defaults(k));
    newGame(rows);
  });
  root.querySelector("#mp-new").addEventListener("click", function () { openSetup(G.players.length); });
  function setSpeed() { speed = { slow: 1.7, normal: 1, fast: 0.35 }[speedSel.value] || 1; root.style.setProperty("--mp-step", 0.13 * speed + "s"); }
  try { speedSel.value = localStorage.getItem("mono-speed") || "normal"; } catch (e) {}
  if (!speedSel.value) speedSel.value = "normal";
  speedSel.addEventListener("change", function () { setSpeed(); try { localStorage.setItem("mono-speed", speedSel.value); } catch (e) {} });
  setSpeed();
  if (window.ResizeObserver) new ResizeObserver(function () { if (G) renderTokens(); }).observe(boardEl);
  newGame([0, 1, 2, 3].map(defaults));
})();

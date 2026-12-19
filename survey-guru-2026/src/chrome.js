// Tambah bar atas (logo + seksyen + no. muka) pada slaid dan header/footer pada halaman A4.
(function () {
  const LOGO = "../assets/logo_t.png";
  const slides = document.querySelectorAll(".slide:not(.cover)");
  const all = document.querySelectorAll(".slide").length;
  slides.forEach((s) => {
    const idx = [...document.querySelectorAll(".slide")].indexOf(s) + 1;
    const top = document.createElement("div");
    top.className = "top";
    top.innerHTML = `<img src="${LOGO}"><div class="sec">${s.dataset.sec || ""}</div><div class="pg">${idx} / ${all}</div>`;
    s.prepend(top);
  });
  const pages = document.querySelectorAll(".page:not(.dcover)");
  const total = document.querySelectorAll(".page").length;
  const doc = document.body.dataset.doc || "";
  pages.forEach((p) => {
    const idx = [...document.querySelectorAll(".page")].indexOf(p) + 1;
    const h = document.createElement("div");
    h.className = "hdr";
    h.innerHTML = `<img src="${LOGO}"><span>${doc}</span>`;
    p.prepend(h);
    const f = document.createElement("div");
    f.className = "ftr";
    f.innerHTML = `<span>Salam AI Academy · Make Your Life Easier with AI.</span><span>Muka ${idx} / ${total}</span>`;
    p.append(f);
  });
})();

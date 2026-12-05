  // ---- Configuration (comes from the PC) -----------------------------------

  var cfg = { theme: "graphite", screens: ["hardware", "ai", "pc", "music", "photos"], rotate: 20, notify: true, sound: true,
              photo_seconds: 10, banner: "",
              game_mode: true, heat_alerts: true, usb_screen: "keep",
              fan_names: {}, cpu_fan: null, claude_limits: false,
              burn_in: true, night_mode: "off", night_hours: "23-7", usb_brightness: null };
  var fanKeys = [];  // original fan names from the last reading ("Fan 1", "GPU"...)

  function fanName(key) { return (cfg.fan_names && cfg.fan_names[key]) || key; }
  var cfgJson = "";

  function applyConfig(newCfg) {
    cfg = newCfg;
    applyTheme(params.get("theme") || cfg.theme);
    show(current);
    startRotation();
    if (settingsOpen) renderSettings();
  }

  function onServerConfig(serverCfg) {
    var json = JSON.stringify(serverCfg || null);
    if (!serverCfg || json === cfgJson) return;
    cfgJson = json;
    applyConfig(serverCfg);
  }

  function saveConfig(changes) {
    var next = {};
    for (var k in cfg) next[k] = cfg[k];
    for (var c in changes) next[c] = changes[c];
    applyConfig(next);
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "config");
    xhr.setRequestHeader("Content-Type", "application/json");
    xhr.send(JSON.stringify(changes));
  }

  // ikinci-ekran: sayfanin isigi bu cihaza ozel (tarayicida saklanir), %60-%200
  function readLight() {
    try { var v = Number(localStorage.getItem("ie_isik")); return v >= 60 && v <= 200 ? v : 100; } catch (e) { return 100; }
  }
  function applyLight(v) {
    document.documentElement.style.filter = v === 100 ? "" : "brightness(" + (v / 100) + ")";
  }
  function saveLight(v) {
    try { localStorage.setItem("ie_isik", String(v)); } catch (e) { /* tarayici izin vermezse yalniz bu oturum */ }
    applyLight(v);
  }
  applyLight(readLight());

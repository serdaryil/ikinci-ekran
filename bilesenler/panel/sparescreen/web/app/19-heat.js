  // ---- Heat alerts ------------------------------------------------------------
  // A part that stays in the red for a while (not a single spike) gets one alert with a
  // chime; it can alert again once it has cooled down to the yellow line.

  var HEAT_AFTER = 30000;  // ms in the red before alerting
  var heat = {};           // part -> {since, alerted}

  var gpuLostAlerted = false;  // ikinci-ekran: kart koptu uyarisi (bir kez, kart geri gelince sifirlanir)

  function checkHeat(sys) {
    if (!sys || sys.error) return;
    if (sys.gpu && sys.gpu.lost) {
      if (!gpuLostAlerted) {
        gpuLostAlerted = true;
        chime();
        toast("attention", "Ekran kartı koptu", (sys.gpu.name || "GPU") + " cevap vermiyor · son ölçümler kaydedildi",
              "alert", 60);
      }
      return;
    }
    gpuLostAlerted = false;
    var parts = [{ id: "cpu", name: "CPU", temp: sys.cpu.temp, limit: sys.cpu.temp_limit, warn: 75, hot: 90 }];
    if (sys.gpu) parts.push({ id: "gpu", name: "GPU", temp: sys.gpu.temp, limit: sys.gpu.temp_limit, warn: 75, hot: 85 });
    var drives = sys.drives || [];
    for (var i = 0; i < drives.length; i++) {
      parts.push({ id: "drive" + i, name: drives[i].name || "Disk", temp: drives[i].temp,
                   limit: drives[i].temp_limit, warn: 60, hot: 70 });
    }
    var now = Date.now();
    for (var j = 0; j < parts.length; j++) {
      var p = parts[j];
      if (!known(p.temp)) continue;
      var levels = tempLevels(p.limit, p.warn, p.hot);
      var state = heat[p.id] || (heat[p.id] = { since: null, alerted: false });
      if (p.temp >= levels[1]) {
        if (state.since === null) state.since = now;
        if (!state.alerted && now - state.since >= HEAT_AFTER && cfg.heat_alerts) {
          state.alerted = true;
          chime();
          toast("attention", p.name + " çok sıcak",
                Math.round(p.temp) + "°C" + (known(p.limit) ? " · " + Math.round(p.limit) + "°C'de yavaşlar" : ""),
                "alert", 15);
        }
      } else {
        state.since = null;
        if (p.temp < levels[0]) state.alerted = false;
      }
    }
  }

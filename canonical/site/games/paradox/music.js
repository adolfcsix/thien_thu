(() => {
  const key = 'xi:game:paradox:music';
  const track = new URL('paradox-theme.mp3', document.currentScript.src);
  let enabled = true;
  let volume = 0.55;
  try {
    const saved = JSON.parse(localStorage.getItem(key));
    if (typeof saved?.enabled === 'boolean') enabled = saved.enabled;
    if (Number.isFinite(saved?.volume)) volume = Math.max(0, Math.min(1, saved.volume));
  } catch {}

  let context;
  let gain;
  let source;
  let loading;
  let loadFailed = false;
  let status;

  function updateStatus() {
    if (!status?.isConnected) return;
    status.textContent = !enabled ? '' : loadFailed ? 'Chưa tải được nhạc. Chạm để thử lại.'
      : context?.state !== 'running' ? 'Chạm màn hình để phát nhạc.' : '';
  }

  function start() {
    if (!enabled || document.hidden) return;
    const Audio = window.AudioContext || window.webkitAudioContext;
    if (!Audio) return;
    if (!context) {
      try { context = new Audio({sampleRate: 32000}); }
      catch { context = new Audio(); }
      context.addEventListener('statechange', updateStatus);
      gain = context.createGain();
      gain.gain.value = volume;
      gain.connect(context.destination);
    }
    // Resume synchronously in the input handler, before fetching or decoding.
    if (context.state !== 'running') context.resume().catch(updateStatus);
    if (source || loading) return;
    loadFailed = false;
    loading = fetch(track).then(response => {
      if (!response.ok) throw Error('PARADOX music unavailable');
      return response.arrayBuffer();
    }).then(bytes => context.decodeAudioData(bytes)).then(buffer => {
      source = context.createBufferSource();
      source.buffer = buffer;
      source.loop = true;
      // The MP3 includes guard samples on both sides of the crossfaded loop.
      source.loopStart = 0.25;
      source.loopEnd = 156.69;
      source.connect(gain);
      source.start(0, source.loopStart);
    }).catch(() => {
      loadFailed = true;
    }).finally(() => {
      loading = null;
      updateStatus();
    });
  }

  function commit() {
    try { localStorage.setItem(key, JSON.stringify({enabled, volume})); } catch {}
    if (gain) {
      gain.gain.cancelScheduledValues(context.currentTime);
      gain.gain.setTargetAtTime(enabled ? volume : 0, context.currentTime, 0.015);
    }
    if (enabled) start();
    updateStatus();
  }

  function addSettings(parent) {
    const group = document.createElement('fieldset');
    group.id = 'paradox-music';
    const title = document.createElement('legend');
    title.textContent = 'Nhạc nền';
    const toggle = document.createElement('button');
    toggle.type = 'button';
    function updateToggle() {
      toggle.textContent = enabled ? 'Nhạc nền: Bật' : 'Nhạc nền: Tắt';
      toggle.setAttribute('aria-pressed', String(enabled));
    }
    updateToggle();
    toggle.onclick = () => {
      enabled = !enabled;
      updateToggle();
      commit();
    };
    const volumeLabel = document.createElement('label');
    const value = document.createElement('span');
    const slider = document.createElement('input');
    slider.type = 'range';
    slider.min = '0';
    slider.max = '100';
    slider.value = String(Math.round(volume * 100));
    slider.setAttribute('aria-label', 'Âm lượng nhạc nền');
    function updateValue() { value.textContent = 'Âm lượng ' + slider.value + '%'; }
    updateValue();
    slider.oninput = () => {
      volume = Number(slider.value) / 100;
      updateValue();
      commit();
    };
    volumeLabel.append(value, slider);
    status = document.createElement('small');
    status.setAttribute('role', 'status');
    group.append(title, toggle, volumeLabel, status);
    parent.prepend(group);
    updateStatus();
  }

  // One player per document. Scene/mode changes only change game state.
  window.paradoxMusic = {addSettings};
  for (const event of ['pointerdown', 'touchend', 'keydown', 'click']) {
    document.addEventListener(event, start, {capture: true, passive: true});
  }
  window.addEventListener('pageshow', start);
  document.addEventListener('visibilitychange', start);
  start();
})();

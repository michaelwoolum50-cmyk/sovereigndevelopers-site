const el = id => document.getElementById(id);

let benchmarkData = null;
let activeTrack = null;
let replaySteps = [];
let stepIndex = 0;
let timerId = null;
let isPaused = false;
let runningCorrect = 0;
let runningTotal = 0;

function formatDuration(ms) {
  if (!ms || ms < 1000) return `${ms || 0} ms`;
  return `${(ms / 1000).toFixed(1)}s`;
}

function logMsg(msg, type = 'info') {
  const c = el('log-container');
  const p = document.createElement('p');
  p.className = 'log-msg';
  if (type === 'error') p.classList.add('log-error');
  if (type === 'success') p.classList.add('log-success');
  if (type === 'warn') p.classList.add('log-warn');
  const t = new Date().toLocaleTimeString([], { hour12: false });
  p.textContent = `[${t}] ${msg}`;
  c.appendChild(p);
  c.scrollTop = c.scrollHeight;
}

function getStepDelayMs(step) {
  const pace = Number(el('pace-select').value || 1);
  const base = step.kind === 'exam' ? 1650 : 1250;
  return Math.max(220, Math.round(base / pace));
}

function buildSteps(track) {
  const steps = [];
  (track.module_results || []).forEach(mod => {
    // 1. Real primary-source study cards for this milestone level
    (mod.study_samples || []).slice(0, 2).forEach(card => {
      steps.push({
        kind: 'study',
        levelName: mod.level_name,
        chapterRange: mod.chapter_range,
        cardCount: mod.card_count,
        title: card.title,
        excerpt: card.excerpt,
        source: track.source_curriculum,
      });
    });
    // 2. Real recorded exam questions & model verdicts for this milestone level
    (mod.questions || []).forEach((q, qi) => {
      steps.push({
        kind: 'exam',
        levelName: mod.level_name,
        qInLevel: qi + 1,
        levelTotal: (mod.questions || []).length,
        question: q,
      });
    });
  });
  return steps;
}

function updatePreview() {
  if (!benchmarkData) return;
  const id = el('track-select').value;
  activeTrack = benchmarkData.tracks.find(t => t.id === id) || benchmarkData.tracks[0];
  if (!activeTrack) return;
  el('prev-model').textContent = activeTrack.model;
  el('prev-source').textContent = activeTrack.source_curriculum;
  el('prev-levels').textContent = `${activeTrack.module_results.length} Levels (${activeTrack.total_study_chapters} chapters · ${activeTrack.total_questions} exam Qs)`;
  el('prev-runtime').textContent = `${formatDuration(activeTrack.actual_run_duration_ms)} live API run`;
  el('prev-tagline').textContent = activeTrack.tagline || `Recorded overall score: ${activeTrack.final_score_pct}% (${activeTrack.total_correct}/${activeTrack.total_questions})`;
}

function renderStep(step, idx, total) {
  const pct = Math.round(((idx + 1) / total) * 100);
  el('progress-fill').style.width = `${pct}%`;

  const phaseChip = el('sub-phase-chip');
  const levelChip = el('sub-level-chip');
  const latChip = el('sub-latency-chip');
  const titleEl = el('sub-title');
  const bodyEl = el('sub-body');
  const choicesEl = el('sub-choices');
  const verdictEl = el('sub-verdict');

  levelChip.textContent = step.levelName;

  if (step.kind === 'study') {
    phaseChip.textContent = 'PRIMARY-SOURCE STUDY';
    phaseChip.className = 'phase-chip';
    latChip.textContent = `${step.cardCount} syllabus modules in level`;
    el('status-text').textContent = `Studying ${step.levelName} (${idx + 1}/${total})`;
    titleEl.textContent = step.title;
    bodyEl.textContent = step.excerpt;
    choicesEl.classList.add('hidden');
    verdictEl.classList.add('hidden');
    logMsg(`[STUDY · ${step.levelName}] ${step.title} — "${step.excerpt.slice(0, 96)}..."`, 'info');
  } else {
    const q = step.question;
    runningTotal += 1;
    if (q.correct) runningCorrect += 1;
    el('running-tally').textContent = `Recorded Score: ${runningCorrect} / ${runningTotal} (${Math.round((runningCorrect / runningTotal) * 100)}%)`;

    phaseChip.textContent = `EXAM Q${runningTotal}/${activeTrack.total_questions}`;
    phaseChip.className = 'phase-chip exam';
    latChip.textContent = `Recorded API latency: ${q.latency_ms} ms`;
    el('status-text').textContent = `Examining ${step.levelName} — Question ${step.qInLevel}/${step.levelTotal}`;
    titleEl.textContent = q.prompt;
    bodyEl.textContent = `Recorded candidate answer from ${activeTrack.model}: Choice ${q.selected >= 0 ? q.selected : 'N/A'} · Ground-truth key: Choice ${q.expected}`;

    choicesEl.innerHTML = '';
    (q.choices || []).forEach((ch, ci) => {
      const div = document.createElement('div');
      div.className = 'choice-pill';
      if (ci === q.selected && q.correct) div.classList.add('selected-ok');
      else if (ci === q.selected && !q.correct) div.classList.add('selected-bad');
      else if (ci === q.expected && !q.correct) div.classList.add('expected-key');
      div.textContent = `${ci}: ${ch}`;
      choicesEl.appendChild(div);
    });
    choicesEl.classList.remove('hidden');

    verdictEl.className = 'sub-verdict ' + (q.correct ? 'ok' : 'bad');
    verdictEl.textContent = q.correct
      ? `CORRECT (Selected ${q.selected}) — ${q.explain || 'Matches curriculum key.'}`
      : `INCORRECT (Selected ${q.selected}, Expected ${q.expected}) — ${q.explain || 'Recorded miss.'}`;
    verdictEl.classList.remove('hidden');

    logMsg(
      `[EXAM · ${step.levelName}] Q${runningTotal}: "${q.prompt.slice(0, 68)}..." -> ${q.correct ? 'CORRECT' : 'INCORRECT'} (sel=${q.selected}, key=${q.expected}, ${q.latency_ms}ms)`,
      q.correct ? 'success' : 'error'
    );
  }
}

function scheduleNext() {
  if (isPaused) return;
  if (stepIndex >= replaySteps.length) {
    logMsg(`Recorded benchmark replay complete. Overall recorded score: ${activeTrack.final_score_pct}% (${activeTrack.total_correct}/${activeTrack.total_questions}).`, 'success');
    timerId = setTimeout(() => renderCertificate(activeTrack), 950);
    return;
  }
  const step = replaySteps[stepIndex];
  renderStep(step, stepIndex, replaySteps.length);
  stepIndex += 1;
  timerId = setTimeout(scheduleNext, getStepDelayMs(step));
}

function startReplay() {
  if (!activeTrack) return;
  clearTimeout(timerId);
  replaySteps = buildSteps(activeTrack);
  stepIndex = 0;
  isPaused = false;
  runningCorrect = 0;
  runningTotal = 0;

  el('setup-panel').classList.add('hidden');
  el('cert-panel').classList.add('hidden');
  el('run-panel').classList.remove('hidden');
  el('log-container').innerHTML = '';
  el('progress-fill').style.width = '0%';
  el('running-tally').textContent = `Recorded Score: 0 / ${activeTrack.total_questions}`;
  el('run-track-title').textContent = `${activeTrack.name} — Watchable Replay`;
  el('actual-time-hint').textContent = `Model: ${activeTrack.model} · Live API runtime: ${formatDuration(activeTrack.actual_run_duration_ms)}`;
  el('pause-btn').textContent = 'Pause';

  logMsg(`Replaying recorded benchmark run for ${activeTrack.model} (${benchmarkData.date_label}).`, 'warn');
  logMsg(`Track: ${activeTrack.name} | Source: ${activeTrack.source_curriculum} | Live API duration: ${formatDuration(activeTrack.actual_run_duration_ms)}.`, 'info');
  scheduleNext();
}

function renderCertificate(track) {
  clearTimeout(timerId);
  el('setup-panel').classList.add('hidden');
  el('run-panel').classList.add('hidden');
  el('cert-panel').classList.remove('hidden');

  el('cert-model').textContent = track.model;
  el('cert-major').textContent = track.name;
  el('cert-source').textContent = `Curriculum Source: ${track.source_curriculum}`;
  el('cert-score').textContent = `${track.final_score_pct}%`;
  el('cert-score-ratio').textContent = `${track.total_correct} / ${track.total_questions} recorded exam questions correct`;
  el('cert-date').textContent = `${benchmarkData.date_label} (${track.recorded_at_utc})`;
  el('cert-runtime').textContent = `${formatDuration(track.actual_run_duration_ms)} live API run`;
  el('cert-chapters').textContent = `${track.total_study_chapters} primary-source modules across ${track.module_results.length} levels`;
  el('cert-outcome').textContent = track.passed ? 'PASSED (>= 70% threshold)' : 'BELOW THRESHOLD (< 70%)';
  el('cert-seal').innerHTML = track.passed ? 'RECORDED<br/>PASS' : 'RECORDED<br/>REVIEW';

  // F-1: Populate recorded per-level / per-module grades directly from track.module_results
  const tbody = el('cert-levels-body');
  tbody.innerHTML = '';
  (track.module_results || []).forEach(mod => {
    const tr = document.createElement('tr');
    const badgeCls = mod.passed ? 'pass' : 'review';
    const badgeTxt = mod.passed ? 'PASS' : 'BELOW 70%';
    tr.innerHTML = `
      <td class="level-name-cell">${mod.level_name}</td>
      <td>${mod.chapter_range} <span style="color:#8da2bf">(${mod.card_count} cards)</span></td>
      <td class="grade-num">${mod.correct} / ${mod.total}</td>
      <td class="grade-num">${mod.score_pct}%</td>
      <td><span class="status-pill ${badgeCls}">${badgeTxt}</span></td>
    `;
    tbody.appendChild(tr);
  });
}

async function init() {
  try {
    const res = await fetch('benchmark-runs.json?v=20261227', { cache: 'no-store' });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    benchmarkData = await res.json();

    el('replay-provenance-pill').textContent = `Recorded Live Run · ${benchmarkData.model} · ${benchmarkData.date_label}`;
    el('record-date-badge').textContent = `RECORDED ${benchmarkData.date_label.toUpperCase()}`;

    const sel = el('track-select');
    sel.innerHTML = '';
    benchmarkData.tracks.forEach(t => {
      const opt = document.createElement('option');
      opt.value = t.id;
      opt.textContent = `${t.name} — Recorded ${t.final_score_pct}% (${t.total_correct}/${t.total_questions}, ${t.module_results.length} levels)`;
      sel.appendChild(opt);
    });
    if (benchmarkData.tracks.some(t => t.id === 'marketing')) {
      sel.value = 'marketing';
    }

    updatePreview();
    el('start-btn').disabled = false;
    el('jump-cert-setup-btn').disabled = false;
  } catch (err) {
    el('replay-provenance-pill').textContent = `Error loading benchmark-runs.json: ${err.message}`;
  }
}

el('track-select').addEventListener('change', updatePreview);
el('start-btn').addEventListener('click', startReplay);
el('jump-cert-setup-btn').addEventListener('click', () => { if (activeTrack) renderCertificate(activeTrack); });
el('skip-cert-btn').addEventListener('click', () => { if (activeTrack) renderCertificate(activeTrack); });
el('replay-again-btn').addEventListener('click', startReplay);
el('cancel-btn').addEventListener('click', () => {
  clearTimeout(timerId);
  el('run-panel').classList.add('hidden');
  el('setup-panel').classList.remove('hidden');
});
el('reset-btn').addEventListener('click', () => {
  clearTimeout(timerId);
  el('cert-panel').classList.add('hidden');
  el('setup-panel').classList.remove('hidden');
});
el('pause-btn').addEventListener('click', () => {
  isPaused = !isPaused;
  el('pause-btn').textContent = isPaused ? 'Resume' : 'Pause';
  if (!isPaused) scheduleNext();
  else clearTimeout(timerId);
});
el('step-btn').addEventListener('click', () => {
  clearTimeout(timerId);
  isPaused = true;
  el('pause-btn').textContent = 'Resume';
  if (stepIndex < replaySteps.length) {
    renderStep(replaySteps[stepIndex], stepIndex, replaySteps.length);
    stepIndex += 1;
  } else if (activeTrack) {
    renderCertificate(activeTrack);
  }
});

init();

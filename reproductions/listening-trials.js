/* AI author: Codex (OpenAI). Anonymous local listening-study UI. */
'use strict';
const study = window.LISTENING_TRIALS;
const byId = id => document.getElementById(id);
const form = byId('select-form');
const trial = byId('trial');
const messages = {
    en: {
        start: 'Start listening', question: 'Comprehension question',
        instructions: 'Listen to each clip and reconstruct the mathematical expression in LaTeX, Unicode, or words. Answer the comprehension question from the audio. Replays are counted. Select a clarity rating.',
        finish: 'You have completed the local instrument. Export your responses if you wish to retain them.',
        transcription: 'Reconstructed expression', answer: 'Answer', clarity: 'Speech clarity (1 = very unclear, 5 = very clear)',
        next: 'Save answer and continue', export: 'Download anonymous responses', item: 'Clip', speed: 'Playback speed',
        noClips: 'There are no verified clips for this form. Generate the stimuli before starting.',
    },
    de: {
        start: 'Hörtest beginnen', question: 'Verständnisfrage',
        instructions: 'Hören Sie jeden Ausschnitt und rekonstruieren Sie den mathematischen Ausdruck in LaTeX, Unicode oder Worten. Beantworten Sie die Verständnisfrage anhand der Aufnahme. Wiederholungen werden gezählt. Bewerten Sie die Verständlichkeit.',
        finish: 'Sie haben den lokalen Hörtest abgeschlossen. Exportieren Sie bei Bedarf Ihre Antworten.',
        transcription: 'Rekonstruierter Ausdruck', answer: 'Antwort', clarity: 'Sprachliche Verständlichkeit (1 = sehr unklar, 5 = sehr klar)',
        next: 'Antwort speichern und weiter', export: 'Anonyme Antworten herunterladen', item: 'Ausschnitt', speed: 'Wiedergabegeschwindigkeit',
        noClips: 'Für dieses Formular fehlen verifizierte Aufnahmen. Erzeugen Sie zuerst die Hörbeispiele.',
    },
};
let currentForm = null;
let currentIndex = 0;
let items = [];
let responses = [];
let plays = 0;
let startTime = 0;
let labels = messages.en;
byId('title').textContent = study.title;
byId('select-form').addEventListener('change', () => {
    const lang = form.value.split('-')[0];
    byId('start').textContent = messages[lang].start;
    byId('instructions').textContent = messages[lang].instructions;
});
byId('start').addEventListener('click', () => {
    currentForm = form.value;
    const lang = currentForm.split('-')[0];
    labels = messages[lang];
    items = study.forms[currentForm] || [];
    if (!items.length) {
        byId('status').textContent = labels.noClips;
        return;
    }
    document.documentElement.lang = lang;
    byId('settings').hidden = true;
    byId('instructions').textContent = labels.instructions;
    byId('transcription-label').textContent = labels.transcription;
    byId('answer-label').textContent = labels.answer;
    byId('clarity-label').textContent = labels.clarity;
    byId('speed-label').textContent = labels.speed;
    byId('submit-response').textContent = labels.next;
    byId('export').textContent = labels.export;
    byId('status').textContent = '';
    currentIndex = 0;
    responses = [];
    trial.hidden = false;
    showItem();
});
const player = byId('player');
player.addEventListener('play', () => { plays += 1; });
byId('speed').addEventListener('change', event => { player.playbackRate = Number(event.target.value); });

function showItem() {
    const item = items[currentIndex];
    plays = 0;
    player.src = item.path;
    player.playbackRate = Number(byId('speed').value);
    byId('ordinal').textContent = `${labels.item} ${currentIndex + 1} / ${items.length}`;
    byId('question').textContent = `${labels.question}: ${item.question}`;
    byId('transcription').value = '';
    byId('answer').value = '';
    byId('clarity').value = '';
    startTime = performance.now();
    byId('ordinal').focus();
}

byId('response-form').addEventListener('submit', event => {
    event.preventDefault();
    player.pause();
    responses.push({
        clip_id: items[currentIndex].clip_id,
        transcription: byId('transcription').value,
        comprehension_answer: byId('answer').value,
        clarity_rating: Number(byId('clarity').value),
        play_events: plays,
        final_playback_rate: player.playbackRate,
        response_elapsed_ms: Math.round(performance.now() - startTime),
    });
    currentIndex++;
    if (currentIndex < items.length) {
        showItem();
        return;
    }
    trial.hidden = true;
    byId('status').textContent = labels.finish;
    byId('export').hidden = false;
});

byId('export').addEventListener('click', () => {
    const payload = {
        attribution: 'AI-authored instrument: Codex (OpenAI); answers provided by the current listener.',
        study: study.study,
        instrument_form: currentForm,
        responses,
    };
    const url = URL.createObjectURL(new Blob([JSON.stringify(payload, null, 2)], {type: 'application/json'}));
    const link = document.createElement('a');
    link.href = url;
    link.download = `${study.study}-responses.json`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
});

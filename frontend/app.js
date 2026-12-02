
        // S10f: the API's address follows the page. An address set by hand comes first. A page that the API itself serves, below "/dashboard/", asks the
        // address it came from: it needs no second origin, whatever host and port the API runs on. The scheme is asked for because a page opened
        // from a file can lie below a folder of that name too, and its origin is the word "null". Every other page gets the default.
        const API_BASE = window.LEADSENSE_API_URL || (['http:', 'https:'].includes(location.protocol) && location.pathname.startsWith('/dashboard/') ? location.origin : 'http://127.0.0.1:8000');
        const ROWS_PER_PAGE = 8;
        // Q37: how long a request may take as a whole, in ms.
        const LOAD_LIMIT_MS = 10000; // the leads come from a local database read
        const SYNC_LIMIT_MS = 20000; // the server allows GitHub 10 s, and the page should hear the server's own answer rather than give up first
        // A sync may show only fixed, allowlisted API details; all other responses use the page's generic failure message.
        const SYNC_REFUSALS = ['Sync was started a moment ago. Try again shortly.', 'GitHub rate limit reached. Try again later.'];
        const SYNC_PROVIDER_FAILURE = 'Could not fetch leads from GitHub.';
        // S9b: one load reads the leads in pages.
        const PAGE_SIZE = 500; // the most the API gives in one answer
        const MAX_PAGES = 20; // then the load stops with what it has, and the line under the table says so in these words
        const CAPPED_NOTE = ` · the load stopped at its limit of ${(PAGE_SIZE * MAX_PAGES).toLocaleString('en-US')}`;
        // Q24: stand-in for one lead row while the first GET /leads/ runs. Same cells and paddings as a real row, and the first cell keeps a real row's avatar and two line boxes, so the table keeps its height when the answer lands.
        const SKELETON_ROW = '<tr class="skeleton-row" aria-hidden="true"><td class="max-w-[370px] px-5 py-4"><div class="flex items-center gap-3"><div class="skeleton-bar h-10 w-10 shrink-0 rounded-xl bg-slate-200"></div><div class="min-w-0"><p class="text-sm"><span class="skeleton-bar inline-block h-3 w-48 rounded bg-slate-200 align-middle"></span></p><p class="mt-1 text-[11px]"><span class="skeleton-bar inline-block h-2.5 w-28 rounded bg-slate-200 align-middle"></span></p></div></div></td><td class="px-4 py-4 text-sm"><span class="skeleton-bar inline-block h-3 w-14 rounded bg-slate-200 align-middle"></span></td><td class="max-w-[190px] px-4 py-4"><div class="flex flex-wrap gap-1.5"><span class="skeleton-bar h-5 w-12 rounded-md bg-slate-200"></span><span class="skeleton-bar h-5 w-16 rounded-md bg-slate-200"></span></div></td><td class="px-4 py-4 text-center"><span class="skeleton-bar inline-block h-6 w-9 rounded-full bg-slate-200 align-middle"></span></td><td class="px-5 py-4 text-right"><span class="skeleton-bar inline-block h-7 w-14 rounded-lg bg-slate-200 align-middle"></span></td></tr>';
        let allLeads = [];
        let leadsCapped = false; // the list above was cut off at the last page a load may read; set where the list is stored and nowhere else
        let filteredLeads = [];
        let currentPage = 1;
        let toastTimer;
        let syncedTimer;
        let firstLoad = true;
        let loadsOut = 0; // loads that have started and not yet ended
        let loadsStarted = 0; // each load takes the next number when it starts
        let shownLoad = 0; // the number of the newest load whose answer is on the screen; 0 until there is one
        let skeletonShown = false;
        let everLoaded = false; // a good answer has arrived at least once; a failed load after that leaves the table as it is
        const counters = {};

        const $ = (id) => document.getElementById(id);
        const NAV_LINK_IDS = ['overview-nav', 'opportunities-nav', 'analytics-nav', 'stack-nav'];

        function setActiveNav(activeId) {
            for (const id of NAV_LINK_IDS) $(id).classList.toggle('active', id === activeId);
        }

        for (const id of NAV_LINK_IDS) $(id).addEventListener('click', () => setActiveNav(id));

        function escapeHtml(value) {
            return String(value ?? '').replace(/[&<>'"]/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[char]));
        }

        // Lead URLs are untrusted: a strict prefix test, so nothing a browser would normalise into another scheme gets through.
        function safeUrl(value) {
            return typeof value === 'string' && /^https?:\/\//i.test(value) ? value : '#';
        }

        function techStack(lead) {
            if (Array.isArray(lead.tech_stack)) return lead.tech_stack;
            // Always a list: text that parses to something else (a quoted word, a number) is one tag.
            try { const parsed = JSON.parse(lead.tech_stack || '[]'); return Array.isArray(parsed) ? parsed : [parsed]; } catch { return lead.tech_stack ? [lead.tech_stack] : []; }
        }

        // What is stored can be shown: an element of the answer passes when the page can count, filter, sort and draw it. That takes a plain object;
        // a source that is text or empty (the row template slices it); printed fields and tags that are text, numbers or booleans, never objects
        // or lists (the tags as the readers get them, since text can parse into anything); and a score that reads as a finite number from 0 up,
        // since "All scores" means a minimum of 0 and the average card needs a number. The score is read last: by then it cannot throw.
        function isLead(value) {
            const prints = (field) => ['string', 'number', 'boolean'].includes(typeof field);
            return Object.prototype.toString.call(value) === '[object Object]'
                && (!value.source || typeof value.source === 'string')
                && [value.title, value.author, value.comfort_score, value.score].every((field) => field == null || prints(field))
                && (value.created_at == null || ['string', 'number'].includes(typeof value.created_at))
                && (value.url == null || typeof value.url === 'string')
                && techStack(value).every(prints)
                && Number.isFinite(scoreOf(value)) && scoreOf(value) >= 0;
        }

        function scoreOf(lead) { return Number(lead.comfort_score ?? lead.score ?? 0); }

        // Q39: the title and the author as the table prints them. The row and the search text both read them here, and each stand-in text exists here only, so a lead is found by what its row says.
        function shownTitle(lead) { return lead.title || 'Untitled opportunity'; }
        function shownAuthor(lead) { return lead.author || 'Unknown'; }
        // Q43: the row's badge: the first two characters of the source in capitals, "L" for a lead without one. Characters are code points, so none is cut in half; capitals come before the cut, so a letter whose capital is two ("ß") cannot make the badge wider than two. An emoji built from several characters may still lose its later parts: two whole ones would not fit the box.
        function sourceBadge(lead) { return Array.from((lead.source || 'L').toUpperCase()).slice(0, 2).join(''); }

        function formatDate(value) {
            if (!value) return 'Recently';
            const date = new Date(value);
            if (Number.isNaN(date.getTime())) return 'Recently';
            return new Intl.DateTimeFormat('en-US', { month: 'short', day: 'numeric' }).format(date);
        }

        function scoreTone(score) {
            if (score >= 5) return 'bg-emerald-50 text-emerald-700';
            if (score >= 4) return 'bg-amber-50 text-amber-700';
            return 'bg-slate-100 text-slate-500';
        }

        function showToast(message) {
            const toast = $('toast');
            toast.textContent = message;
            toast.classList.add('toast-shown');
            clearTimeout(toastTimer);
            toastTimer = setTimeout(() => toast.classList.remove('toast-shown'), 3200);
        }

        function renderChart() {
            const chart = $('pipeline-chart');
            const today = new Date();
            today.setHours(0, 0, 0, 0);
            const days = Array.from({ length: 7 }, (_, index) => {
                const day = new Date(today);
                day.setDate(today.getDate() - 6 + index);
                return day;
            });
            const dayKey = (date) => `${date.getFullYear()}-${date.getMonth()}-${date.getDate()}`;
            const counts = new Map(days.map((date) => [dayKey(date), 0]));
            allLeads.forEach((lead) => {
                if (lead.created_at == null) return;
                const date = new Date(lead.created_at);
                if (!Number.isFinite(date.getTime())) return;
                const key = dayKey(date);
                if (counts.has(key)) counts.set(key, counts.get(key) + 1);
            });
            const points = days.map((date) => counts.get(dayKey(date)));
            const max = Math.max(1, ...points);
            const coordinates = points.map((point, index) => `${(index / (points.length - 1)) * 600},${135 - (point / max) * 95}`).join(' ');
            chart.innerHTML = `<defs><linearGradient id="chart-fill" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#74b2dc" stop-opacity=".32"/><stop offset="1" stop-color="#74b2dc" stop-opacity="0"/></linearGradient></defs><polyline points="0,135 ${coordinates} 600,135" fill="url(#chart-fill)" stroke="none"/><polyline points="${coordinates}" fill="none" stroke="#4d98c8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>`;
            const dateFormat = new Intl.DateTimeFormat('en-US', { weekday: 'short', month: 'numeric', day: 'numeric' });
            [0, 2, 4, 6].forEach((dayIndex, labelIndex) => {
                $(`pipeline-label-${labelIndex}`).textContent = dateFormat.format(days[dayIndex]);
            });
        }

        // Q25: the stat numbers count up to their value. Motion made in script has to opt in by itself, so this answers "may it move, and how"
        // only when the tab is visible, the browser reports no reduced-motion preference, and the duration and curve can be read from the CSS
        // motion tokens (the motion budget stays in the local stylesheet). In every other case it returns null or throws, and the value is written at once.
        function motionTime(name) { // a time token in ms; throws when it cannot be read, and each caller then takes its static path
            const time = /^([\d.]+)(m?)s$/.exec(getComputedStyle(document.documentElement).getPropertyValue(name).trim());
            return time[1] * (time[2] ? 1 : 1000);
        }

        function countMotion() {
            if (motionOff()) return null;
            const duration = motionTime('--motion-slow');
            const [x1, y1, x2, y2] = /^cubic-bezier\(([^)]+)\)$/.exec(getComputedStyle(document.documentElement).getPropertyValue('--motion-ease-enter').trim())[1].split(',').map(Number);
            if (!(duration > 0) || ![x1, y1, x2, y2].every(Number.isFinite)) return null;
            const curve = (a, b, t) => 3 * a * t * (1 - t) ** 2 + 3 * b * t ** 2 * (1 - t) + t ** 3;
            // Eased progress: solve the curve's x for t by bisection, then read y. Clamped, so a count never leaves the range between its start and its end.
            const ease = (x) => {
                let low = 0, high = 1;
                for (let i = 0; i < 20; i++) { const mid = (low + high) / 2; if (curve(x1, x2, mid) < x) low = mid; else high = mid; }
                return Math.min(1, Math.max(0, curve(y1, y2, (low + high) / 2)));
            };
            return { duration, ease };
        }

        // The one opt-in test for motion made in script (the count-up above, the cross-fade of Q28a): it stays off unless the tab is visible and the browser reports no reduced-motion preference.
        function motionOff() { return document.visibilityState !== 'visible' || !window.matchMedia('(prefers-reduced-motion: no-preference)').matches; }

        // "format" turns a number into the card's text and is used for every frame and for the end, so the digits never change style mid-count.
        function countTo(id, value, format) {
            const element = $(id);
            const counter = counters[id] ||= { shown: 0, text: null, frame: 0, timer: 0 };
            const text = format(value);
            if (text === counter.text) return; // the same text as last time, or already on its way there: nothing new to draw the eye to
            const stop = () => { if (counter.frame) cancelAnimationFrame(counter.frame); clearTimeout(counter.timer); counter.frame = counter.timer = 0; };
            // The only place a final value is written. It never waits for a frame: the timer below gets here when frames stop coming (a hidden tab).
            const finish = () => { stop(); counter.shown = value; element.textContent = text; };
            stop();
            counter.text = text;
            try {
                const motion = countMotion();
                const from = counter.shown;
                if (!motion || from === value) return finish();
                let started;
                const step = (now) => {
                    started ??= now;
                    const progress = (now - started) / motion.duration;
                    if (progress >= 1) return finish();
                    counter.shown = from + (value - from) * motion.ease(progress);
                    element.textContent = format(counter.shown);
                    counter.frame = requestAnimationFrame(step);
                };
                counter.frame = requestAnimationFrame(step);
                counter.timer = setTimeout(finish, motion.duration);
            } catch { finish(); }
        }

        function renderStats() {
            const count = allLeads.length;
            const scores = allLeads.map(scoreOf);
            const highMatches = scores.filter((score) => score >= 4).length;
            const average = count ? scores.reduce((sum, score) => sum + score, 0) / count : 0;
            const whole = (number) => Math.round(number).toLocaleString('en-US');
            const sources = new Set(allLeads.map((lead) => lead.source).filter(Boolean)).size;
            // Q12: counted in a Map, which has no names of its own: a tag called "constructor" is a tag like any other. The key is the text a row prints for the tag,
            // so the number 1 and the text "1" are one tag. A Map keeps the order of first sight and the sort is stable: among equal counts the tag seen first is on top.
            // Q42: the card says leads, so a lead counts once for a tag however often it carries it: its tag texts go through a Set first, which keeps the order of first sight as well.
            const stacks = new Map();
            allLeads.forEach((lead) => new Set(techStack(lead).map(String)).forEach((name) => stacks.set(name, (stacks.get(name) || 0) + 1)));
            const top = [...stacks].sort((a, b) => b[1] - a[1])[0];
            countTo('total-leads', count, whole);
            countTo('high-score', highMatches, whole);
            countTo('average-score', average, (number) => number.toFixed(1));
            countTo('source-count', sources, whole);
            $('top-stack').textContent = top ? top[0] : '—';
            $('top-stack-count').textContent = top ? `${top[1]} lead${top[1] === 1 ? '' : 's'}` : 'No data';
        }

        // The table body has two writers only. Every real change goes through setRows, so the placeholders and the busy state always leave together.
        function setRows(html) {
            const body = $('leads-table-body');
            body.innerHTML = html;
            body.removeAttribute('aria-busy');
            skeletonShown = false;
        }

        // Called by the first load only, from inside its try: if anything before the answer throws, there is either no skeleton at all or the error row.
        function showSkeleton() {
            const body = $('leads-table-body');
            body.innerHTML = SKELETON_ROW.repeat(ROWS_PER_PAGE);
            body.setAttribute('aria-busy', 'true');
            skeletonShown = true;
            setFooter('Loading opportunities…');
        }

        // The footer under a table that holds no leads to count (the placeholders, the error row): one text, and no page to turn to.
        function setFooter(text) {
            $('pagination-info').textContent = text;
            $('prev-page').disabled = $('next-page').disabled = true;
        }

        // Q28a: a change of the score filter or of the sort is one deliberate action that replaces the whole table, so the browser cross-fades it where
        // it can (a view transition; its look is the browser's default until Q28b). Typed search, page turns and the render a load does itself never
        // come here. "render" runs exactly once and with no argument: directly and at once when the browser has no such function, when motion is off,
        // or when the fade cannot be started; otherwise inside the fade, a moment later, which is fine for a render that reads the controls and the
        // leads when it runs.
        function crossFade(render) {
            let ran = false;
            const once = () => { if (ran) return; ran = true; render(); };
            let fade;
            try {
                if (typeof document.startViewTransition === 'function' && !motionOff()) fade = document.startViewTransition(once);
            } catch (error) { console.error('LeadSense cross-fade error:', error); }
            if (!fade) return once();
            // An error thrown by the render inside the fade arrives on updateCallbackDone and is written once. "finished" repeats it, and "ready" also
            // rejects when a newer change cuts this fade short, which is no error: both are heard and say nothing, so no rejection is left unhandled.
            Promise.resolve(fade.updateCallbackDone).catch((error) => console.error('LeadSense table render error:', error));
            [fade.ready, fade.finished].forEach((promise) => Promise.resolve(promise).catch(() => {}));
        }

        function applyFilters(enter = false) {
            const query = $('search-input')?.value.trim().toLowerCase() || '';
            const minimumScore = Number($('score-filter').value) || 0;
            const sort = $('sort-select').value;
            filteredLeads = allLeads.filter((lead) => {
                const stack = techStack(lead).join(' ');
                const haystack = `${shownTitle(lead)} ${shownAuthor(lead)} ${lead.source || ''} ${stack}`.toLowerCase();
                return scoreOf(lead) >= minimumScore && haystack.includes(query);
            });
            filteredLeads.sort((a, b) => {
                if (sort === 'score') return scoreOf(b) - scoreOf(a);
                const aDate = new Date(a.created_at || 0).getTime();
                const bDate = new Date(b.created_at || 0).getTime();
                const safeADate = Number.isFinite(aDate) ? aDate : 0;
                const safeBDate = Number.isFinite(bDate) ? bDate : 0;
                return sort === 'oldest' ? safeADate - safeBDate : safeBDate - safeADate;
            });
            currentPage = 1;
            renderTable(enter);
        }

        function renderTable(enter = false) {
            // Until the first good answer the table holds the placeholders or the error row, not leads: a filter or page change waits for that answer, which reads the filters itself.
            if (skeletonShown || !everLoaded) return;
            const start = (currentPage - 1) * ROWS_PER_PAGE;
            const visible = filteredLeads.slice(start, start + ROWS_PER_PAGE);
            if (!visible.length) {
                setRows(`<tr><td colspan="5" class="px-5 py-14 text-center"><div class="mx-auto mb-3 flex h-10 w-10 items-center justify-center rounded-full bg-slate-100 text-slate-400">⌕</div><p class="font-semibold text-slate-600">No matching opportunities</p><p class="mt-1 text-xs text-slate-400">Try changing your search or score filter.</p></td></tr>`);
            } else {
                setRows(visible.map((lead) => {
                    const stack = techStack(lead);
                    const score = scoreOf(lead);
                    const title = escapeHtml(shownTitle(lead));
                    const url = escapeHtml(safeUrl(lead.url));
                    const titleLink = url === '#' ? `<span class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</span>` : `<a href="${url}" target="_blank" rel="noopener noreferrer" class="one-line text-sm font-bold text-slate-800 group-hover:text-blue-600">${title}</a>`;
                    const viewLink = url === '#' ? '' : `<a href="${url}" target="_blank" rel="noopener noreferrer" class="inline-flex rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-bold text-slate-600 hover:border-slate-900 hover:bg-slate-900 hover:text-white">View</a>`;
                    // S40c: the author is the one piece of outside text that shares a line with the page's own words, so it is isolated: a direction override or a right-to-left name in it cannot reorder "By", the dot and the date. The title, the source and each tag are the whole content of a box of their own.
                    return `<tr class="lead-row group${enter ? ' row-enter' : ''}"><td class="max-w-[370px] px-5 py-4"><div class="flex items-center gap-3"><div class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-slate-100 text-xs font-bold text-slate-600">${escapeHtml(sourceBadge(lead))}</div><div class="min-w-0">${titleLink}<p class="mt-1 text-[11px] font-medium text-slate-400">By <bdi>${escapeHtml(shownAuthor(lead))}</bdi> <span class="mx-1">·</span> ${formatDate(lead.created_at)}</p></div></div></td><td class="px-4 py-4 text-sm font-semibold text-slate-600">${escapeHtml(lead.source || '—')}</td><td class="max-w-[190px] px-4 py-4"><div class="flex flex-wrap gap-1.5">${stack.slice(0, 3).map((item) => `<span class="rounded-md bg-slate-50 px-2 py-1 text-[10px] font-bold text-slate-500">${escapeHtml(item)}</span>`).join('') || '<span class="text-xs text-slate-400">Uncategorized</span>'}</div></td><td class="px-4 py-4 text-center"><span class="score-pill inline-flex justify-center rounded-full px-2.5 py-1 text-xs font-bold ${scoreTone(score)}">${score}</span></td><td class="px-5 py-4 text-right">${viewLink}</td></tr>`;
                }).join(''));
            }
            const totalPages = Math.ceil(filteredLeads.length / ROWS_PER_PAGE);
            $('pagination-info').textContent = (filteredLeads.length ? `Showing ${(start + 1).toLocaleString('en-US')}–${Math.min(start + ROWS_PER_PAGE, filteredLeads.length).toLocaleString('en-US')} of ${filteredLeads.length.toLocaleString('en-US')}` : 'No opportunities found') + (leadsCapped ? CAPPED_NOTE : '');
            $('prev-page').disabled = currentPage <= 1;
            $('next-page').disabled = currentPage >= totalPages || totalPages === 0;
        }

        // Q37: gives a piece of work a time limit. "work" gets a signal for its fetch; when the time is up, the fetch or the body read that is
        // still out rejects, and the caller's own failure path runs. Built from AbortController and a timer, not from AbortSignal.timeout:
        // one path in every browser that has fetch, and the timer is gone as soon as the work ends.
        async function withTimeLimit(ms, work) {
            const controller = new AbortController();
            const timer = setTimeout(() => controller.abort(), ms);
            try { return await work(controller.signal); } finally { clearTimeout(timer); }
        }

        // S9b: every page of the leads, for one load. Asks for the next page until one comes back short, and gives up after the last page a load may
        // read, which it reports as "capped". Each page is checked before anything of it is kept: a list (anything else would make every later filter
        // change throw), not longer than asked for (then it is not this API's answer), every element a lead. Whatever fails throws, so the caller gets
        // the whole list or nothing. A sync that lands between two requests moves the later leads down by one, so a lead can come twice: leads with
        // the same id are one lead and the first seen stays; a lead without an id is always kept.
        async function fetchLeads(signal) {
            const leads = [];
            const seen = new Set();
            for (let page = 0; page < MAX_PAGES; page++) {
                const response = await fetch(`${API_BASE}/leads/?limit=${PAGE_SIZE}&offset=${page * PAGE_SIZE}`, { headers: { Accept: 'application/json' }, signal });
                if (!response.ok) throw new Error(`API returned ${response.status}`);
                const batch = await response.json();
                if (!Array.isArray(batch)) throw new Error('API answer is not a list');
                if (batch.length > PAGE_SIZE) throw new Error('API answer is longer than asked for');
                if (!batch.every(isLead)) throw new Error('API answer holds an element that is not a lead');
                for (const lead of batch) { if (lead.id == null || !seen.has(lead.id)) leads.push(lead); seen.add(lead.id); }
                if (batch.length < PAGE_SIZE) return { leads, capped: false };
            }
            return { leads, capped: true };
        }

        // Q26b: the refresh button shows work exactly while a load is out. Loads overlap (a refresh during the first load or during a sync's reload),
        // so the class follows the count and not whichever load ends first. The button stays enabled: a disabled button drops keyboard focus,
        // and a second refresh is harmless.
        function trackLoad(change) {
            loadsOut += change;
            $('refresh-button').classList.toggle('loading', loadsOut > 0);
        }

        // Q36: loads overlap and end in any order, so the screen never goes back to an older request. A load that is older than the answer on the
        // screen changes nothing and says nothing, whether it brought a good answer or failed. The comparison is with the newest answer shown,
        // not the newest load started: when the newer load fails, an older good answer is still the best there is. The error row waits for
        // the last load out, because one that is still out may yet bring rows.
        async function loadLeads(showError = true) {
            const first = firstLoad;
            firstLoad = false;
            const mine = ++loadsStarted;
            trackLoad(1);
            try {
                if (first) showSkeleton();
                // The limit covers the whole load, every page and every body: a server can send its headers and then stall.
                const { leads, capped } = await withTimeLimit(LOAD_LIMIT_MS, fetchLeads);
                if (mine < shownLoad) return true;
                // S9b: the one place that stores the leads, reached with every page or not at all; the flag is set with them, so it always tells of the list that is stored.
                allLeads = leads;
                leadsCapped = capped;
                renderStats();
                renderChart();
                // An answer counts once it is shown: if its render throws, the claim (the flag and this load's number) is taken back here. Nothing waits between these reads and the end of the render, so the values put back cannot be stale.
                const before = everLoaded;
                const shownBefore = shownLoad;
                everLoaded = true;
                shownLoad = mine;
                skeletonShown = false;
                // The first rows take the placeholders' place as they are: the section's own entrance (Q22) may still be running, and a second fade inside it would overlap. Later loads bring rows in with the row entrance (Q23).
                try { applyFilters(!first); } catch (error) { everLoaded = before; shownLoad = shownBefore; throw error; }
                $('last-updated').textContent = `Updated ${new Intl.DateTimeFormat('en-US', { hour: 'numeric', minute: '2-digit' }).format(new Date())}`;
                return true;
            } catch (error) {
                console.error('LeadSense API error:', error);
                if (mine < shownLoad) return true;
                // The table always shows the last good answer, so a failed refresh changes nothing in it and the toast is the only sign. The error row is for a table that never had an answer.
                if (!everLoaded && loadsOut === 1) { setRows('<tr><td colspan="5" class="px-5 py-14 text-center text-sm font-semibold text-rose-500">Backend unavailable. Start FastAPI and refresh.</td></tr>'); setFooter('Could not load opportunities'); }
                if (showError || first) showToast('Could not connect to the LeadSense API.');
                return false;
            } finally { trackLoad(-1); }
        }

        // Q26: after a sync that worked the button shows a tick for --motion-hold, then drops it by itself. The tick is for the eye only
        // (aria-hidden; the toast is the one announcement). If the hold time cannot be read there is no tick, rather than one that could stay.
        function showSynced(button) {
            try {
                const hold = motionTime('--motion-hold');
                if (!(hold > 0)) return;
                button.classList.add('synced');
                syncedTimer = setTimeout(() => button.classList.remove('synced'), hold);
            } catch { button.classList.remove('synced'); }
        }

        async function forceSync() {
            const button = $('sync-button');
            let worked = false;
            // A click during the tick starts clean: the old tick and its timer go first, so that timer can never cut into a later state.
            clearTimeout(syncedTimer);
            button.classList.remove('synced');
            button.classList.add('loading');
            button.disabled = true;
            button.querySelector('span').textContent = 'Syncing GitHub…';
            try {
                const added = await withTimeLimit(SYNC_LIMIT_MS, async (signal) => {
                    const response = await fetch(`${API_BASE}/leads/sync?keyword=fastapi`, { method: 'POST', headers: { Accept: 'application/json' }, signal });
                    if (!response.ok) {
                        const allowedDetails = response.status === 429 ? SYNC_REFUSALS : response.status === 502 ? [SYNC_PROVIDER_FAILURE] : [];
                        const body = allowedDetails.length ? await response.json().catch(() => ({})) : {};
                        const detail = body?.detail;
                        throw new Error(`Sync returned ${response.status}`, { cause: allowedDetails.includes(detail) ? detail : null });
                    }
                    return response.json();
                });
                // Q38: used only once it is known to be a list, the same rule as for the leads (Q34). Anything else did not come from this API, so the sync counts as failed: nothing is fetched again and nothing is claimed.
                if (!Array.isArray(added)) throw new Error('Sync answer is not a list');
                if (!await loadLeads(false)) { showToast('Sync completed, but leads could not be refreshed.'); return; }
                showToast(`${added.length} new opportunit${added.length === 1 ? 'y' : 'ies'} added.`);
                worked = true;
            } catch (error) { console.error('Sync error:', error); showToast([...SYNC_REFUSALS, SYNC_PROVIDER_FAILURE].includes(error.cause) ? error.cause : 'Sync failed. Check that the backend is running.'); }
            finally {
                button.classList.remove('loading'); button.disabled = false; button.querySelector('span').textContent = 'Force sync now';
                if (worked) showSynced(button);
            }
        }

        $('search-input').addEventListener('input', () => applyFilters());
        $('score-filter').addEventListener('change', () => crossFade(applyFilters));
        $('sort-select').addEventListener('change', () => crossFade(applyFilters));
        $('prev-page').addEventListener('click', () => { if (currentPage > 1) { currentPage--; renderTable(true); } });
        $('next-page').addEventListener('click', () => { if (currentPage < Math.ceil(filteredLeads.length / ROWS_PER_PAGE)) { currentPage++; renderTable(true); } });
        $('refresh-button').addEventListener('click', () => loadLeads());
        $('sync-button').addEventListener('click', forceSync);
        loadLeads();

export const meta = {
  name: 'figaro-solve-round2',
  description: 'Solve clusters of unsolved Le Figaro cipher ads, verify each family twice, stop at 50 ads or 10 families',
  phases: [
    { title: 'Solve', detail: 'one solver agent per cluster, priority order, 5 at a time' },
    { title: 'Verify', detail: 'mechanical re-implementation + adversarial skeptic per family' },
  ],
}

const W = 'C:\\Users\\daniel.navarro\\Documents\\Figaro_work'
const CLUSTERS = args.clusters
const MAX_ADS = 50, MAX_FAM = 10, POOL = 5

const AD = {
  type: 'object',
  properties: {
    ref: { type: 'string' },
    status: { type: 'string', enum: ['solved', 'partial', 'unsolved'] },
    raw_decryption: { type: 'string' },
    plaintext: { type: 'string' },
    translation_en: { type: 'string' },
    key_summary: { type: 'string', description: 'this ad\'s own key line if it differs from the family key_summary, else empty' },
    cipher_method: { type: 'string', description: 'this ad\'s own cipher method if it differs from the family, else empty' },
    notes: { type: 'array', items: { type: 'string' } },
    uncertain: { type: 'boolean' },
    transcription_corrections: { type: 'string', description: 'symbols where the scan differs from the transcription (checked on the image), else empty' },
  },
  required: ['ref', 'status', 'raw_decryption', 'plaintext', 'translation_en', 'key_summary', 'cipher_method', 'notes', 'uncertain', 'transcription_corrections'],
}
const SOLVER = {
  type: 'object',
  properties: {
    families: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          family_name: { type: 'string', description: 'short name, e.g. "R", "SALAM", "L. C. 15", "Simple keys", or an existing solved family name such as "One writer"' },
          years: { type: 'string', description: 'e.g. 1879 or 1879-1882' },
          language: { type: 'string' },
          description: { type: 'string', description: '2-4 sentences for the family README: ads, who/what, cipher in plain words' },
          cipher_method: { type: 'string' },
          key_summary: { type: 'string' },
          key_table_md: { type: 'string' },
          key_spec: { type: 'string', description: 'exact machine-precise key or rule, enough for an independent re-implementation' },
          solver_script: { type: 'string' },
          ads: { type: 'array', items: AD },
        },
        required: ['family_name', 'years', 'language', 'description', 'cipher_method', 'key_summary', 'key_table_md', 'key_spec', 'solver_script', 'ads'],
      },
    },
    unsolved: { type: 'array', items: { type: 'object', properties: { ref: { type: 'string' }, reason: { type: 'string' } }, required: ['ref', 'reason'] } },
    cct_gaps: { type: 'array', items: { type: 'object', properties: { use_case: { type: 'string' }, details: { type: 'string' }, refs: { type: 'array', items: { type: 'string' } } }, required: ['use_case', 'details', 'refs'] } },
    methods_tried: { type: 'string' },
  },
  required: ['families', 'unsolved', 'cct_gaps', 'methods_tried'],
}
const VERDICT = {
  type: 'object',
  properties: {
    ads: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          ref: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'doubtful', 'refuted'] },
          reason: { type: 'string' },
          corrected_raw_decryption: { type: 'string', description: 'only if you fixed slips, else empty' },
          corrected_plaintext: { type: 'string', description: 'only if you fixed slips, else empty' },
        },
        required: ['ref', 'verdict', 'reason', 'corrected_raw_decryption', 'corrected_plaintext'],
      },
    },
    family_verdict: { type: 'string', enum: ['confirmed', 'doubtful', 'refuted'] },
    summary: { type: 'string' },
  },
  required: ['ads', 'family_verdict', 'summary'],
}

const solverPrompt = c => `You are solving one cluster of 19th-century Le Figaro personal-column cipher ads.
First read the brief ${W}\\BRIEF.md (paths, Python, CPU rule, evidence standard, report conventions) and the docstring of ${W}\\figlib.py.

Cluster: ${c.name}. Scratch folder: ${W}\\agents\\${c.name}\\ (create it; keep your scripts there).
Ads (refs in corpus.json): ${c.refs.join(', ')}
Observations so far (hypotheses from a first read — verify, extend or reject them): ${c.hint}

Task: identify the cipher system(s) and keys, decrypt every ad you can, check the scans for the symbols your reading depends on, and return the structured result.
- Group ads that share one key into one family entry. Ads read with their own simple key (Caesar, Atbash, reversal ...) go into ONE family entry named "Simple keys" with each ad's key in its key_summary/cipher_method fields. An ad that fits an already solved family's key (see the Solved README) goes into a family entry with that family's name.
- Put every ref you could not read in "unsolved" with the reason (code/book cipher, too short, unknown system, what you tried).
- Mark status "partial" when only part of an ad is read; never present a guess as solved. Use (?) and [ ] as the brief says.
- key_spec must let an independent verifier re-implement the key exactly (full symbol table or exact rule, alphabet used, how numbers/0-prefixes/word breaks are read).
- Report in cct_gaps anything you needed that the CCT cannot do.
Spend real effort: this is the main work. But if the cluster is clearly a code (book or phrase list) or nothing works after a systematic attempt, stop and report what you tried.`

const mechPrompt = (c, f) => `Independent MECHANICAL verification of a claimed decryption of Le Figaro cipher ads.
Read ${W}\\BRIEF.md first. Do NOT reuse the solver's scripts or output files: write your own decoder in ${W}\\agents\\verify-mech-${c.name}\\ (create it).
For each ad below: load its ciphertext from ${W}\\corpus.json, apply the claimed key exactly as specified in key_spec (and the ad's own key_summary when given), and compare your output with the claimed raw_decryption token by token. Open the scan (Le Figaro Unsolved\\images\\<ref>.jpg, Read tool) and check every enciphered symbol where your decoder disagrees or where the claim relies on a transcription correction or a printer error.
Verdict per ad: "confirmed" = the key reproduces the raw decryption apart from printer errors the scan supports; "doubtful" = unexplained differences remain; "refuted" = the key does not produce the reading. If you can fix small slips in the claimed texts, give corrected_raw_decryption / corrected_plaintext (else empty strings).
Claimed family (JSON): ${JSON.stringify(f)}`

const skepPrompt = (c, f) => `ADVERSARIAL review of a claimed decryption of Le Figaro cipher ads: try to REFUTE it.
Read ${W}\\BRIEF.md first (evidence standard). You may run code in ${W}\\agents\\verify-skeptic-${c.name}\\ (create it; one process at a time).
Check: Is the cipher system plausible for 1875-1900 and is the key ONE consistent rule across these ads? Count the free key choices against the number of enciphered symbols: could an annealer have fitted this reading to noise? Test it where you can (e.g. solve the ads one at a time or on shuffled text and see whether equally "good" readings appear; check that rival keys read worse). Do the plaintexts make sense in context (heading, clear words, dates, signature) without excessive [insertions] or forced word splits? Look at the scans for symbols the reading depends on.
Verdict per ad: "confirmed" = the key is right and the reading as a whole is correct even if a few words are marked (?); "doubtful"; "refuted". Default to "doubtful" when you cannot convince yourself. Give corrected texts only if you are sure (else empty strings).
Claimed family (JSON): ${JSON.stringify(f)}`

const results = []
let accAds = 0
const accFamilies = new Set()
const queue = CLUSTERS.slice()
const stopped = () => accAds >= MAX_ADS || accFamilies.size >= MAX_FAM

async function handle(c) {
  const sol = await agent(solverPrompt(c), { label: `solve:${c.name}`, phase: 'Solve', schema: SOLVER })
  if (!sol) { results.push({ cluster: c.name, error: 'solver returned nothing' }); return }
  const fams = sol.families.filter(f => f.ads.some(a => a.status !== 'unsolved'))
  const verified = await parallel(fams.map(f => async () => {
    const claim = { ...f, ads: f.ads.filter(a => a.status !== 'unsolved') }
    const [mech, skep] = await parallel([
      () => agent(mechPrompt(c, claim), { label: `verify-mech:${c.name}:${f.family_name}`, phase: 'Verify', schema: VERDICT }),
      () => agent(skepPrompt(c, claim), { label: `verify-skeptic:${c.name}:${f.family_name}`, phase: 'Verify', schema: VERDICT }),
    ])
    const v = r => (mech && skep) ? [mech.ads.find(x => x.ref === r), skep.ads.find(x => x.ref === r)] : [null, null]
    const accepted = claim.ads.filter(a => { const [m, s] = v(a.ref); return m && s && m.verdict === 'confirmed' && s.verdict === 'confirmed' }).map(a => a.ref)
    return { family: f, mech, skep, accepted }
  }))
  for (const vf of verified.filter(Boolean)) {
    if (vf.accepted.length) {
      accAds += vf.accepted.length
      accFamilies.add(vf.family.family_name.toLowerCase())
    }
  }
  results.push({ cluster: c.name, solver: sol, verified: verified.filter(Boolean) })
  log(`${c.name}: ${verified.filter(Boolean).map(v => `${v.family.family_name} ${v.accepted.length}/${v.family.ads.filter(a => a.status !== 'unsolved').length}`).join(', ') || 'nothing solved'} | total accepted ${accAds} ads, ${accFamilies.size} families`)
}

async function worker() {
  while (queue.length) {
    if (stopped()) return
    const c = queue.shift()
    await handle(c)
  }
}
await Promise.all(Array.from({ length: POOL }, () => worker()))
const notStarted = queue.map(c => c.name)
if (notStarted.length) log(`Stop rule reached (${accAds} ads, ${accFamilies.size} families); clusters not started: ${notStarted.join(', ')}`)
return { accAds, families: [...accFamilies], notStarted, results }

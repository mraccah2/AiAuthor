# The weapon and its development timeline

Status: PROPOSAL for Moshik (2026-12-05). Revised after a separate expert-reviewer pass (see the end).
Builds on `breakers-design.md`.

Research behind it:
- `research/source-notes/secret-program-timelines.md` (real black programs)
- `research/source-notes/weapon-realism.md` (silos, submarines, warning time, law)
- `research/source-notes/breakers-home.md` and `first-strike-china.md`
- Frontier-AI facts in section 1, with sources

Moshik, 2026-12-05:
- The President is fictional.
- The book reads as "current day" and is set in 2027 without saying so.
- The breakthrough comes from frontier-lab-level AI research, in early 2026 or 2027.

Invention boundary:
- The only physics invention is the Seyari field drive and what follows from it (X-003).
- Everything else must respect the real numbers in `weapon-realism.md`.

## 1. The real AI backdrop (verified, 2025-2026)
- **Frontier models on classified weapons-lab machines:**
  - Jan 2025: OpenAI and the national labs agree to put its models on lab systems.
  - Aug 2025: Los Alamos runs "OpenAI's latest o-series reasoning models" on Venado, which had moved to a
    classified network that year. "This is the first time that OpenAI's reasoning models are being used for
    national security applications" (Lab Director Thom Mason).
- **Frontier labs inside the Pentagon:** in July 2025 the Pentagon's AI office (CDAO) gave Anthropic, Google, OpenAI
  and xAI contracts of up to $200M each for national-security work.
- **The Genesis Mission:**
  - EO 14363, Nov 2025; one-year report, Nov 2026.
  - More than $5B in federal and $2.4B in industry commitments.
  - A Model Access Gateway to frontier models; 297 research teams.
  - New AI machines: Lux at Oak Ridge, online in under a year.
- **Lab results already claimed (DOE, Mar 2026):** self-driving labs and AI agents report 10-100x speedups. A-Lab
  claims more than 100x from idea to synthesis and test. Los Alamos's SPARK aims to cut alloy discovery "from
  decades to months". FORESIGHT reports 1 day instead of 12-18 months.
- **Frontier models doing real research:**
  - GPT-5 science report (Nov 2025, with Livermore's Brian Spears among the authors).
  - AlphaEvolve improved the best known answer on 23 of 67 open problems.
  - A 42-year-old optimization question was proved with ChatGPT's help.
  - Quanta, Apr 2026: "The AI Revolution in Math Has Arrived."
  - Caveat: Tao calls it "scattered successes among a big sea of unreported failures", and humans verify every step.
- **Sources:**
  - LANL/DOE, Venado and frontier models, 28 Aug 2025 (tier 1): https://www.energy.gov/node/4852451
  - CDAO frontier AI partnerships, Jul 2025 (tier 1):
    https://www.ai.mil/Latest/News-Press/PR-View/Article/4242822/cdao-announces-partnerships-with-frontier-ai-companies-to-address-national-secu/
  - DOE, "The Genesis Mission at One Year", Nov 2026 (tier 1): https://www.energy.gov/node/4861365
  - DOE lab contributions to the Genesis Mission, Mar 2026 (tier 1):
    https://science.osti.gov/-/media/About/pdf/scac/meetings/2026/lab-contributions-to-GM-03-24-2026v2.pdf
  - Bubeck et al., "Early science acceleration experiments with GPT-5", arXiv 2511.16072, Nov 2025 (tier 2)
  - Quanta, "The AI Revolution in Math Has Arrived", 13 Apr 2026 (tier 3; AlphaEvolve 23 of 67; Ryu's proof of the
    Nesterov question, arXiv 2510.23513): https://quantamagazine.org/the-ai-revolution-in-math-has-arrived-20260413/
- **The texture this gives the book:**
  - Mathematicians say "I can suddenly do an experiment in 20 minutes that two years ago would have taken me two
    weeks" (Williamson, Quanta).
  - The Breakers' engineers sound the same about the drive, and they share the caveat: the models are confidently
    wrong, and the humans can no longer fully check them.

## 2. Development timeline
The rule from real black programs (timelines note):
- Concept to prototype takes 1.5-3 years.
- First flight to operational capability takes 2-8 years; the F-117 did it in 28 months.
- Exotic fleets are small and built at single digits a year, with losses on the way.
- Our program is at the fast edge, and only because the hulls, materials and the unit already existed when the
  drive finally worked.

| Years | Step | Real basis |
|---|---|---|
| 1950s-1990s | Retrieval and study of Seyari hardware; materials and partial physics; no working drive. Custody moves from government to a contractor (the claimed "legacy program" shape) | Grusch's claims (claimed only); waived-SAP structure (breakers-home) |
| 2000s-2018 | "Hull programs": low-observable airframes and pressure hulls built around Seyari materials, waiting for a drive. Hidden among real black programs | Tacit Blue, RQ-170 and RQ-180 as cover-era analogues (timelines note) |
| 2019-2023 | Machine learning on forty years of measurements, on classified lab machines (Sierra-era); partial field effects in the lab; Block 0 test rigs | Lab AI before frontier models; El Capitan came later (No. 1 from Nov 2024) |
| 2023-2025 | Block 0 craft fly tethered, then free, at the edge of control. One is lost in a crash at a test range. | Early losses are normal: Have Blue, F-117, A-12 |
| Aug 2025 | Frontier reasoning models reach classified lab machines | Venado, verified |
| Late 2025 to early 2026: the breakthrough | First, months of confident wrong answers. Then a frontier-class reasoning model, a version behind the public one because it runs air-gapped, works in a loop with reinforcement learning against forty years of measured data and the self-driving test rigs. It finds a control law that keeps the field stable. Humans verify it works on the rigs; they cannot fully explain why. | Real pattern: gains on well-posed, checkable problems with humans verifying (section 1). Real precedent: DeepMind's RL controller for the TCV tokamak plasma (Nature, 2022; verify). The invention is what it solved |
| Mid 2026 | First stable Block 1 flight. A retrofit kit for the existing hulls, including the Block 0 survivors, goes into concurrent production. Two craft are flying. A failed live-fire of the kinetic rounds | B-21: low-rate production 2.5 months after first flight; F-117 concurrency; early failures are normal |
| Late 2026 | Four craft. The first transmedium runs at an undersea test range | AUTEC (Andros, Bahamas) is a real Navy undersea range |
| Early 2027 | Six craft. The Air Force operating unit stands up at a remote range: night-only, flying cover aircraft, a few hundred cleared people and a few thousand across the contractor. Unit people say they were "read on"; each hull has its own mod state, checked on a per-tail sheet before each sortie | Tonopah's 4450th: night-only, A-7 cover, weekly commuting; F-117 tail-by-tail differences (timelines note) |
| **2027, the book** | Eight craft, all Block 1 standard (Block 0 hulls retrofitted); two more due within months. Only 3-4 are declared ready, under a Quick Reaction Capability backed by a Joint Emergent Operational Need, a wartime-style gamble; the rest are still in test. A rehearsal off a US submarine base is recorded by Mercer's daughter's boat, with a Seyari craft shadowing it. Planned emergency operational capability coincides with the final file release. | Leaks come from deployment and sightings (timelines note) |

**Why this holds up:**
- From first stable flight (mid 2026) to emergency capability (2027) is about 9-15 months, against the F-117's 28
  months from first flight to IOC. It holds only for a handful of craft declared under an emergency process, and
  only because airframes, materials, the unit's infrastructure and the money were already in place.
- AI compressed the last mile, as research says it does (design and iteration). It did not compress fabrication,
  test or certification.
- Testing is thin and certification is bent. Under DoDD 3000.09 an autonomous weapon needs senior sign-off, or a
  Deputy Secretary waiver reported to Congress. The Breakers have neither. Breaking a directive is not a crime in
  itself, but the cover-up is: funds spent outside their purpose (Antideficiency Act), false statements, and the
  reports to Congress that were never made (10 U.S.C. 119; FY2026 NDAA s.1061 per the reviewer; verify). Mercer can
  prove those.

## 3. The weapon, with real numbers

> Superseded in part by `race-motive.md` (2026-12-05): the Breakers' plan is now to sever China's command and
> strike only the units that can still fire (under 100 first-wave aimpoints). The full counterforce counts below
> describe the option they abandoned as impossible; keep them for the Chairman's argument.
The plan is no longer "eight craft kill everything in minutes". Real numbers make that impossible:
- There are 600-850 aimpoints.
- China's alert reaches its command in about 3-4 minutes.
- That would be one kill every 5-12 seconds per craft.

So the craft solve only the two things nothing real can, and the plan's other gaps become the drama.
- **The submarines:**
  - On a typical day only one or two Type 094 boats are at sea (8 Mar 2026: four at Longpo, two at Bohai;
    weapon-realism.md).
  - Boats at sea are trailed from below for weeks by a craft that moves from air to sea at will. Radio does not reach
    a submerged craft, and China has seabed sensors in the bastion. So the attack is pre-authorized, time-on-target
    autonomy: the craft fires at a set time with no human in the loop. That is the core violation of DoDD 3000.09 and
    good drama.
  - Boats in port, including any in the underground pens at Yulin, must be struck at the pier. That is a louder strike
    and needs more rounds.
  - Each boat carries about 140 crew and 12 missiles. Sinking a boat kills its crew.
- **The mobile launchers (DF-41, DF-31AG):**
  - Watching the garrisons is what satellites already do. The craft must also be the shooters, which makes the count
    worse.
  - Brigades that disperse into tunnels or the field are the plan's accepted failure. The 1991 Scud hunt is the
    precedent: crews fired and hid in minutes.
- **The silos (about 320 solid-fuel plus about 48 dispersed DF-5; 1,500 psi assumed):**
  - A kill needs about 2 GJ placed within about 5 m. The research advises about 10 GJ for margin.
  - A craft-launched round of about 150 kg at 5 km/s carries about 1.9 GJ (calculated: 448 kg TNT equivalent). That
    sits exactly at the threshold, so single-shot kill probability is below 0.9 and the plan needs two rounds per
    silo: about 740 rounds.
  - Round guidance to 2-3 m at 5 km/s through plasma and ablation, and the field-accelerated launcher, are both part
    of invention X-003.
  - The round production line is itself a leak (a contractor, a lot number, a test failure).
- **The count does not close, and the book says so:**
  - Eight craft with magazines of 40-60 rounds hold 320-480 rounds, about half what the silos alone need, before the
    ~300 DF-26 launchers, the H-6N bombers and the boats in port.
  - The Breakers' real plan is damage limitation: kill the boats, both silo fields of solid-fuel missiles that can
    reach the US, and the bomber bases, and let Golden Dome catch the "ragged remnant".
  - The Chairman of the Joint Chiefs takes that apart in the one principals scene. That is why they need ten craft
    and the 2027 window, and why every week Mercer costs them matters.
- **What the craft cannot do:**
  - They cannot reach the deep tunnels or the Qinling warhead store. Kinetic hits make craters, not deep holes.
  - They cannot destroy separately stored warheads, so China keeps the means to rebuild its forces.
  - They cannot guarantee every boat and every launcher: "near zero is not zero".
  - They cannot avoid Russia. Russia's November 2024 doctrine names a "massive launch" of air and space attack weapons
    crossing Russia's border as grounds for nuclear use. The deeper risk is that China shares warning data with
    Russia, which helped build its early-warning system (2019). One short scene on the Russian side shows it.

## 4. How the pieces lock into the plot
- **The daughter's recording:** a Block 1 craft trailing a US submarine as rehearsal for trailing Chinese ones, and
  a Seyari craft trailing it. The rehearsal itself is the leak (deployment is how real secrets crack).
- **The buried report:** a US submarine that detects an unknown trailer files a contact report up the submarine
  force chain. A small Navy compartment is read in, and it buries the report. Mercer finds it.
- **The Seyari's fear:** a craft that can trail a submarine in a bastion can find a subsea enclave. The hunters were
  rehearsing on our boats; the Seyari watched them learn.
- **Mercer's proof** has four parts: the waiver that was never signed, the thin test record, the buried contact
  report, and the lost Block 0 craft from 2024. Its crash site is the kind of thing a site-exploitation veteran finds.
- **The clock:** emergency operational capability plus ten craft, timed to the final file release. The planted
  "final disclosure" (the alien story) is meant to absorb any sightings.

## 5. Reviewer fixes applied (2026-12-05)
- The submarines: most are in port, so pier strikes plus 1-2 boats trailed at sea; the attack is pre-authorized
  autonomy.
- Timeline arithmetic corrected (9-15 months from first stable flight); 3-4 craft declared under a QRC/JEON gamble.
- The legal exposure is the cover-up (funds, false statements, unreported programs), not the directive itself.
- Silo arithmetic: two shots per silo, about 740 rounds; the count does not close and the plan is damage limitation.
- El Capitan anachronism fixed; AI sources added.
- Round guidance added to X-003; a production line and a failed live-fire added.
- The submarine contact report: buried by a Navy compartment.
- Mobile launchers: the craft must shoot; dispersal is the accepted failure.
- Russia: warning-data sharing.
- Block 0 hulls retrofitted.
- The breakthrough framed as an RL control law after months of wrong answers, run on an air-gapped model a version
  behind.
- This file supersedes the timeline and counts in `breakers-design.md`.

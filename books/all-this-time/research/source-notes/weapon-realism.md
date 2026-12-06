# Weapon realism: the real constraints on a "hunter craft" disarming strike on China

Purpose: everything about the strike except the field drive must be believable. This note sets out the real-world
limits the 8-12 autonomous transmedium hunter craft must work within: silo hardness and the energy needed to defeat
it, finding mobile launchers and SSBNs, China's warning clock, US command and law, and the human cost.
Researched 2026-12-05 (story "now"). Companion to `first-strike-china.md` (force counts, politics); this note does
not repeat its force tables except where a number drives a constraint. Not yet entered in `sources.csv` /
`facts.csv`; the main session assigns IDs.

**Tiers:** 1 official/primary, 2 expert/academic, 3 reputable journalism, 4 blog/advocacy, 5 unsourced.
**Status:** verified (primary, or two good sources agree) / claimed (one party's assertion) / disputed (credible
sources disagree) / calculated (arithmetic done here from cited inputs; the method is shown). "Memory" means the
researcher's background knowledge of a well-known source, not re-fetched this session: check before prose asserts it.
"Not found" means searched for and not found in a usable source.

---

## 1. Silo hardness and how to beat it

### 1.1 How hard are the silos?

| Claim | Source (tier) | Status |
|---|---|---|
| Assumed hardness: US silos 2,000 psi; Russian 900-1,500 psi; Chinese 450-1,500 psi. For China the "safer assumption" is "nothing below 1,500 psi"; 450 psi for older silos is called "nothing more than speculation." | Ryan Snyder, "Assessing the Lethality of Conventional Weapons against Strategic Missile Silos in the United States, Russia, and China," *Science & Global Security* 32:1-3 (2024), pp. 105-173, Table 1 (2) | verified (as an academic estimate; true Chinese hardness is not public) |
| Russian silos in 1985 had "a maximum hardness of 1,500 psi." | Snyder 2024, citing older US assessments (2) | claimed |
| Popular claims that the new Chinese silos are "ultra-hardened" (e.g. 3,000+ psi). | NextBigFuture, Aug 2021 (4) | unverified; no tier 1-2 source found. Do not let narration assert it. |
| Hardness of the new Yumen / Hami / Yulin (Hanggin) silos specifically. | — | not found |

Writing note: psi here is the peak air overpressure (from a nuclear burst) a silo is designed to survive. It is a
nuclear-era yardstick. Snyder converts it to an equivalent ground-shock standard for conventional weapons.

### 1.2 What conventional weapons can do (the key finding)

| Claim | Source (tier) | Status |
|---|---|---|
| Conventional weapons can kill silos if they land close enough. Single-shot kill probability (SSKP) against a 1,500 psi silo of 3 m radius: Tomahawk 0.998 at 3 m CEP, 1.00 at 2 m; JASSM 0.921 at 3 m, 0.997 at 2 m. | Snyder 2024, Table 4 (2) | verified (model result) |
| Against a 2,000 psi (US-class) silo: Tomahawk 0.976 at 3 m CEP; JASSM 0.741 at 3 m, 0.952 at 2 m. | Snyder 2024, Table 5 (2) | verified (model result) |
| Lethal radius of a conventional warhead vs a 1,500 psi silo (3 m silo radius): Tomahawk 8.93 m, JASSM 5.61 m (measured from silo centre). | Snyder 2024 (2) | verified (model result) |
| Nuclear comparison: W87 (300 kt, 120 m CEP) SSKP 0.96 vs 1,500 psi; W88 (455 kt, 90 m CEP) 1.00. | Snyder 2024, Table 8 (2) | verified (model result) |
| Abstract: conventional SSKPs "typically well above 90%" given metre-class accuracy. | Snyder 2024 (2) | verified |

**What this means for the story:** the real barrier to a conventional silo kill is not energy, it is
*accuracy and access*. A ~450 kg-class warhead within about 5-9 m of the silo centre is enough in Snyder's model.
The hunter craft does not need city-busting energy per silo; it needs metre-level placement on ~370 targets in
minutes, without being shot down or seen early. Caveat: Snyder's model concerns killing the silo structure by ground
shock; a weapon may also achieve a "mission kill" by jamming the closure door or damaging the missile, which needs
less. Mission-kill thresholds for Chinese silos: not found.

### 1.3 Massive Ordnance Penetrator (GBU-57)

| Claim | Source (tier) | Status |
|---|---|---|
| ~30,000 lb (13,600 kg), 20.5 ft (6.25 m) long, carried by B-2. | The Defense Post, "A Guide to GBU-57," 1 Jul 2026 (3) | verified (matches many reports) |
| Penetrates "up to 200 feet (61 m) of reinforced concrete or multiple layers of hardened soil." | The Defense Post 2026 (3) | disputed: other reports give ~200 ft of earth and much less for high-strength concrete. Official figure: not found. |
| Used on Fordow and Natanz, Iran, June 2025. Reported 14 MOPs dropped. | Defense Post (3) for use; number from memory of the 22 Jun 2025 Joint Staff briefing | use verified; number from memory, check |
| Questions whether MOPs reached the deepest halls at Fordow. | NPR, 25 Jun 2025 (3) | disputed |

Relevance: MOP is a slow, gravity weapon from a B-2 over the target. It is irrelevant to a minutes-long, 370-silo
strike (US B-2 fleet ~19-20 aircraft, from memory, check). It is useful as the reader's mental yardstick: "a bunker
buster weighs 14 tonnes and still might not reach the bottom."

### 1.4 Kinetic impactors: the arithmetic

Kinetic energy per kilogram, E = ½v². TNT equivalent: 4.184 MJ per kg of TNT. (calculated)

| Impact speed | MJ per kg | kg TNT-equivalent per kg of impactor |
|---|---|---|
| 1 km/s | 0.5 | 0.12 |
| 2 km/s | 2.0 | 0.48 |
| 3 km/s | 4.5 | 1.08 (break-even with TNT) |
| 3.4 km/s (~Mach 10) | 5.78 | 1.38 |
| 5 km/s | 12.5 | 2.99 |
| 8 km/s (orbital) | 32.0 | 7.65 |
| 10 km/s | 50.0 | 11.95 |

Above ~3 km/s an inert mass carries more energy than the same mass of TNT. Below ~3 km/s it carries less.

**Mass needed to match a Tomahawk/JASSM-class (~450 kg TNT) silo kill** (calculated; 450 kg x 4.184 MJ = 1.88 GJ):
1 km/s: 3,770 kg; 2 km/s: 940 kg; 3 km/s: 420 kg; 5 km/s: 150 kg; 8 km/s: 59 kg.

**To match a ~2,400 kg-TNT energy (a generous safety margin, roughly MOP-explosive class):** 3 km/s: 2,230 kg;
5 km/s: 800 kg; 8 km/s: 310 kg. (calculated; the MOP explosive fill was not confirmed in a source this session)

Caveat (important): energy equivalence is crude. Explosive and impact energy couple into the ground differently;
a penetrating impactor buries its energy and can couple to ground shock *better* than a surface burst, but much of a
very fast impactor's energy goes into vaporising itself and the target face. Treat the numbers as order-of-magnitude.

### 1.5 Penetration physics and "rods from God"

| Claim | Source (tier) | Status |
|---|---|---|
| A steel rod needs ~0.5 km/s to penetrate concrete; casing survival limits impact to "less than about three kilometers per second" even for the hardest steels; above a few km/s the impactor deforms or melts. | Robert W. Nelson, "Low-Yield Earth-Penetrating Nuclear Weapons," FAS Public Interest Report 54:1 (2001) / *Science & Global Security* 10 (2002) (2) | verified |
| Upper bound on penetration depth ~10 x penetrator length ("about 100 feet for a 10 foot missile"); real depths "well below this." Depth scales with penetrator length and density, inversely with target density, and depends only weakly on penetrator strength. | Nelson 2001/2002 (2) | verified |
| 2003 USAF "Hypervelocity Rod Bundles": tungsten rods ~6.1 m x 0.3 m, >8.2 t each, impact ~Mach 10 (~3.4 km/s); 6-8 satellites per orbit give a 12-15 minute response. | USAF *Transformation Flight Plan* 2003, via Wikipedia "Kinetic bombardment" (1 via 4) | claimed (concept only; never built) |
| Energy of that rod: ½ x 8,200 kg x (3,400 m/s)² = 47 GJ = ~11.3 t TNT. | calculated (Wikipedia's ~11.5 t agrees) | calculated |
| Critique: atmospheric drag strips most orbital speed (8 km/s in orbit, ~3 km/s at impact); a conventional bomb of similar mass does similar damage more cheaply. | Wikipedia, citing RAND *Space Weapons, Earth Wars* (2002) and others (4, pointing to 2) | verified (consensus) |

Hydrodynamic penetration (memory, standard textbook physics, check before prose quotes it): above a few km/s a long
rod behaves like a fluid jet and penetration depth plateaus at roughly L x √(ρ_rod / ρ_target). For tungsten
(19.3 g/cm³) into concrete (~2.4 g/cm³) that is ~2.8 x the rod's length. **Going faster makes a bigger crater, not a
deeper hole.** A 1 m tungsten rod at 5 km/s makes a shallow, wide crater, not a 30 m shaft.

**Practical consequence:** an impactor faster than ~3 km/s is effectively a small explosive charge that goes off at
the surface. That suits silos (whose weak point is the closure and headworks), and is useless against deep tunnels.

### 1.6 Real prompt-strike weapons in late 2026 (comparison set)

| Claim | Source (tier) | Status |
|---|---|---|
| Army LRHW "Dark Eagle": range reported at 1,725 miles; glide body Mach 5+; conventional precision strike; battery = 4 launchers, up to 8 rounds. Battery 1 (JBLM) not before Q2 FY2026; Battery 2 not before Q2 FY2027. | CRS IF11991, 7 Jul 2026 (1) | verified |
| Navy CPS (same booster): design not finalised as of Jan 2026. | CRS IF11991, 7 Jul 2026 (1) | verified |
| Air Force ARRW (AGM-183A), cancelled in 2023 budgets, revived in FY2026 and reported moved into production, Oct 2026. | The Aviationist, 27 Oct 2026; DefenseScoop, Jun 2025 (3) | claimed |
| Terminal (impact) speed of US glide bodies. | — | not found (public figures give "Mach 5+" in flight, not impact speed) |
| Number of US prompt hypersonic rounds available end-2026: at most tens (8 per LRHW battery). | CRS (1); calculated | calculated |

Story use: the entire real US hypersonic inventory in Dec 2026 could not service even 5% of China's silo
aimpoints. That is why the fictional craft matter to the faction.

---

## 2. Finding mobile missiles and submarines

### 2.1 Why hunting mobiles is hard

| Claim | Source (tier) | Status |
|---|---|---|
| 1991: Iraq fired 86 Scuds (40 at Israel, 46 at Saudi Arabia). Coalition flew 2,493 sorties against Scud targets. Launch rate fell from ~5/day to ~1/day but never stopped. Crews fired and hid "within minutes." | *Air & Space Forces Magazine*, "Scud War, Round Two" (3) | verified |
| No reliable count of mobile launchers destroyed; postwar accounts showed many survived. | Same (3); Gulf War Air Power Survey (1, memory: found no confirmed kills of mobile launchers by aircraft; check) | verified (tally unknown); GWAPS detail from memory |
| Austin Long and Brendan Rittenhouse Green, "Stalking the Secure Second Strike: Intelligence, Counterforce, and Nuclear Strategy," *Journal of Strategic Studies* 38:1-2 (Jan-Feb 2015). | SIWPS listing (2) | citation verified; content: memory — argues that Cold War US intelligence (SOSUS, trailing, signals intelligence) made Soviet forces more vulnerable than assumed, and that counterforce hinges on intelligence more than weapons. Check before quoting. |
| Keir A. Lieber and Daryl G. Press, "The New Era of Counterforce: Technological Change and the Future of Nuclear Deterrence," *International Security* 41:4 (Spring 2017), pp. 9-49: accuracy and remote sensing are eroding the ability to hide and protect nuclear forces; "nuclear deterrence is neither automatic nor permanent." | Belfer abstract (2) | verified (abstract); internal data points not fetched |

### 2.2 China's mobile and hidden forces

| Claim | Source (tier) | Status |
|---|---|---|
| ~28 DF-41 launchers in at least three brigades; DF-31AG in seven brigades; DF-31A ~24 launchers. ICBM brigade = 6-12 launchers; PLARF bases 61-66 command missiles, each controls 6-8 brigades. ~475 ICBM launchers in total (DoD: 550 launchers, 400 missiles). | Kristensen et al., "Chinese nuclear weapons, 2026," *Bulletin of the Atomic Scientists*, Jul 2026 (2) | verified (estimate) |
| DF-26 (dual-capable IRBM): ~300 launchers, eight brigades. | Same (2) | verified (estimate) |
| Underground complexes at the silo fields: one at Yumen (two adits under construction, Mar 2026), two at Hami; none found at Yulin. | Same (2) | verified (imagery) |
| "Underground Great Wall": PLA tunnel network for missile storage and movement; widely repeated length ~5,000 km. | Karber, Georgetown study 2011 (2/4, student-led); critique by Carnegie, "An Alternative Explanation," Oct 2011 (2) | disputed (existence of tunnels verified; length and warhead claims disputed) |
| Most warheads are held at regional storage and a central facility in the Qinling mountains; normal alert "moderate." | Kristensen et al. 2026 (2) | claimed (expert estimate) |
| Over 100 solid-fuel silos "likely loaded" with DF-31-class ICBMs. | DoD CMPR 2025 (1); FAS found no imagery evidence of widespread loading (2) | disputed |

Plot consequence: in peacetime many launchers may be **without mated warheads**, but the warheads in the Qinling
store and regional stores are then the real target. A "disarming" strike that misses the stores misses the weapons.
Deeply buried stores are beyond any kinetic impactor (section 1.5).

### 2.3 Type 094 SSBNs and the bastion

| Claim | Source (tier) | Status |
|---|---|---|
| Six Type 094 (Jin) SSBNs, 12 tubes each, based at Longpo naval base, Yalong Bay, Hainan. On 8 Mar 2026, four were at Longpo and two at the Bohai shipyard. Patrols "near-continuous" since 2021. JL-3 range ~10,000 km. | Kristensen et al. 2026 (2) | verified (estimate/imagery) |
| Crew 140; ~11,000 t submerged; 137 m long. | Wikipedia "Type 094 submarine" (4, citing open references) | claimed (crew figure common; official PLA figure not found) |
| ONI 2009: Type 094 noisier than late-1970s Soviet SSBNs. | ONI via Wikipedia (1 via 4) | claimed (dated) |
| Type 094 surfaced in public view in the Taiwan Strait in 2020, 2021, 2024. | Wikipedia (4) | claimed |
| Patrol area: South China Sea bastion close to Hainan; China has laid many seabed sensors in the South and East China Seas. | Jones & Victor, Brookings 2026 (2); SCMP 2025 (3) | verified (general) |

### 2.4 Can SSBNs be found? The 2026 studies

| Claim | Source (tier) | Status |
|---|---|---|
| Eli Sanchez, "Seeing Through Transparent Oceans: Emerging Technology, Submarine Vulnerability," *International Security* 51:1 (Summer 2026), pp. 123-163 (DOI 10.1162/ISEC.a.417). Of the emerging technologies in the "transparent oceans" debate, only AI applied to passive sonar signal processing improves detection, and the gain is "evolutionary rather than revolutionary." A threat to SSBNs is "highly unlikely" in the coming decades. | Belfer summary (2) | verified (abstract); the full text's detection ranges not fetched |
| Bruce Jones and David G. Victor, "AI below the waterline: Limits and opportunities as AI shapes undersea warfare," Brookings Foreign Policy, 2026 (file dated Sep 2026). Radio does not travel in water, so undersea "kill webs" are infeasible; expect "pods" of crewed and uncrewed vehicles. Sensing "generally must be done close to the target." AI may favour the "home team," e.g. China in its near seas. | Brookings PDF (2) | verified |
| Undersea data links are short: lab lasers 1.5 m to 250 m; acoustic-to-air link 400 bit/s only in flat calm. | Jones & Victor 2026 (2) | verified |
| Magnetic anomaly detection (MAD): slant range ~500 m; 450-800 m horizontal at 200 m above the submarine, under 150 m at 400 m altitude. Field falls with the cube of distance: a 100 m submarine gives ~13 nT at 500 m, 1.65 nT at 1 km, 0.01 nT at 5 km. | Wikipedia "Magnetic anomaly detector," citing studies (4 pointing to 2) | claimed (consistent across sources) |
| Quantum (SQUID, atomic) magnetometers improve sensitivity, but the inverse-cube law and ocean background noise cap the gain. | MIT thesis 2025; arXiv 2103.12548 (2) | claimed (general) |
| Passive acoustic detection range on a Type 094 in South China Sea conditions. | — | not found (classified; depends on sound channel, shipping noise, depth) |
| Satellite SAR / optical can see surface wakes and surface ships, not a submerged SSBN at depth; non-acoustic wake detection remains contested. | Sanchez 2026 abstract (2); USNI Proceedings 2017 on Russian non-acoustic ASW (3) | disputed |

**Area arithmetic** (calculated): the South China Sea is ~3.5 million km² (memory; check). A sensor that only sees
1 km to either side sweeps 2 km x speed. At 1,000 km/h one craft sweeps 2,000 km² per hour, so a blind search of
the whole sea takes ~1,750 craft-hours. Twelve craft would need ~6 days. **Conclusion: the hunters cannot search
for an SSBN at strike time. They must already be trailing it**, from the moment it leaves Longpo, as US attack
submarines trailed Soviet boats in the Cold War (Long & Green). That is a plot asset: the trail is weeks of
dangerous, deniable, pre-strike activity that can be detected.

---

## 3. China's warning and response clock

| Claim | Source (tier) | Status |
|---|---|---|
| China is building an "early warning counterstrike" (EWCS) capability "similar to launch on warning." | DoD CMPR 2024 and 2025 (1), via FAS (2) | verified (as DoD assessment) |
| TJS/Huoyan-1 infrared satellites "can reportedly detect an incoming ICBM within 90 seconds of launch"; alerts reach a command centre "within three to four minutes"; large phased-array radars "probably can corroborate" the alert. | DoD CMPR 2025 (1), quoted by FAS (2) | claimed (DoD wording "reportedly") |
| Five Huoyan/TJS early-warning satellites in GEO as of early 2025. | Kristensen et al. 2026 (2) | verified (estimate) |
| Assessed LPAR sites include Sheyang (Jiangsu), Korla (Xinjiang), Jiamusi (Heilongjiang), Jinan (Shandong); seven LPARs feed PLA Aerospace Force Base 37. | Decker Eveleth, CASI (Air University) 2024, via "Orders and Observations" Substack (2 via 4) | claimed |
| Putin, 3 Oct 2019: "We are now helping our Chinese partners to create a missile-attack warning system." Vympel NPO said it was "modelling" the system. | Wikipedia, citing AP, Moscow Times, TASS (3) | verified |
| Russia hopes to link the systems; Voronezh radar may be the basis. | Same (3/4) | claimed |
| China over-the-horizon radar coverage specifics. | — | not found in a usable source |
| China's leadership may have "single-digit to low-double-digit minutes" to authorize retaliation; trans-Pacific ICBM flight ~30 minutes. | "Orders and Observations" Substack (4) | claimed (illustrative, unsourced timeline) |
| Launch-on-warning is not confirmed as China's actual posture; DoD calls it a capability being pursued. | DoD (1); Kristensen et al. call alert "moderate" (2) | disputed |
| Time for a Chinese silo ICBM to launch once ordered. | — | not found |

**Clock arithmetic for the story** (calculated, using the DoD figures):
- Detection: 90 s after a rocket launch. The fictional craft may have no rocket plume; the IR satellites are tuned
  for plumes. The LPARs and air-defence radars would still see objects moving fast in the atmosphere. Whether
  China sees the hunters at all is the field drive's business, so the author must decide it and stay consistent.
- Alert to command: 3-4 minutes. Decision: unknown, call it 5-15 minutes (claimed only).
- So once anything is detected, the strike must complete in **about 5-10 minutes** to beat a launch-on-warning
  decision, and in under ~4 minutes to beat the alert reaching the command centre.
- Per-craft workload (calculated): ~600 launch-capable aimpoints (≈370 silos + ≈200 mobile ICBM/DF-26 nuclear
  launchers + bombers + SSBNs, simplifying) / 8 craft = 75 each; / 12 craft = 50 each. In a 10-minute window that
  is one kill every 8-12 seconds per craft, sustained, with no misses. Adding DF-26 launchers in full (~300) pushes
  the total past 800.
- Distances (calculated from FAS areas): the three silo fields are each ~1,000 km²; 120 silos in 1,110 km² gives
  ~3 km silo spacing. The fields are hundreds of kilometres apart; Longpo is ~2,000 km from the western fields
  (memory; measure on a map before prose).

---

## 4. Command, control and law

### 4.1 Autonomy policy

| Claim | Source (tier) | Status |
|---|---|---|
| DoD Directive 3000.09, "Autonomy in Weapon Systems," first issued Nov 2012, updated 25 Jan 2023. An autonomous weapon system "once activated, can select and engage targets without further intervention by an operator." Systems must allow "appropriate levels of human judgment over the use of force" (not manual control). | DoDD 3000.09 (1); CRS IF11150 (1) | verified |
| Senior review: before formal development, USD(Policy), VCJCS and USD(R&E) approve; before fielding, USD(P), VCJCS and USD(A&S) approve. Deputy Secretary of Defense may waive in "urgent military need." | CRS IF11150 (1) | verified |
| Congress: FY2024 NDAA s.251 (notify changes within 30 days); FY2025 NDAA s.1066 (annual report through 2029); FY2026 NDAA s.1061 (notify any waiver). | CRS IF11150 (1) | verified |
| DoD also styles itself "Department of War" under EO 14347 (Sep 2025). | CRS IF11150 (1) | verified |

Story use: a secret faction fielding autonomous killers needs the three signatures or a DepSecDef waiver, and since
FY2026 a waiver must be reported to Congress. Either the paper trail exists (and can be found) or the faction broke
the directive (and someone knows).

### 4.2 Targeting and approval

| Claim | Source (tier) | Status |
|---|---|---|
| CJCSI 3160.01 (No-Strike and Collateral Damage Estimation methodology; 2009 copy released via ACLU FOIA): five CDE levels; targets whose expected collateral damage exceeds ROE thresholds go to the Sensitive Target Approval and Review (STAR) process; "Operation-specific ROE ... issued by the Secretary of Defense and/or the President will dictate decision authorities." | CJCSI 3160.01, 13 Feb 2009 (1) | verified (2009 version; current version not public) |
| Joint targeting doctrine is JP 3-60 (2018 version released under FOIA). | DoD FOIA reading room (1) | verified (existence) |
| A first strike on another nuclear power's strategic forces would require the President's order; under the Constitution and War Powers Resolution, Congress must be notified within 48 hours of introducing forces into hostilities. | Memory (War Powers Resolution, 50 USC 1543) | memory; check |
| Global strike responsibility: US Strategic Command holds global strike; INDOPACOM owns the theatre; Joint Staff J3 runs operations. | Memory (Unified Command Plan, not public in full) | memory; check |
| How many planners a ~1,000-aimpoint simultaneous strike needs. | — | not found. No public source gives a figure. Do not invent one; if the book needs a number, mark it invention. |

### 4.3 Law of armed conflict

| Claim | Status |
|---|---|
| UN Charter Art. 2(4) bans the use of force; Art. 51 preserves self-defence "if an armed attack occurs." A preventive strike on a state that has not attacked and is not about to is unlawful under the dominant reading; "anticipatory" self-defence (the 1837 *Caroline* standard: necessity "instant, overwhelming, leaving no choice of means") is contested and needs an imminent threat. | Memory (UN Charter text, tier 1; *Caroline* correspondence). Verified text, not re-fetched. |
| Strategic nuclear forces are lawful military objectives in war; the issue is *jus ad bellum* (starting the war), plus proportionality and precautions for nearby civilians (*jus in bello*). | Memory (Additional Protocol I arts. 51-52, 57; the US is not party to AP I but accepts much as custom). Check. |

---

## 5. Casualties and consequences

| Claim | Source (tier) | Status |
|---|---|---|
| A limited, accurate US *nuclear* attack on China's then ~20 long-range missile silos could cause "as many as 11 million casualties," fallout across three provinces. | Kristensen, Norris, McKinzie, *Chinese Nuclear Forces and U.S. Nuclear War Planning*, FAS/NRDC, Nov 2006 (2) | verified (model estimate) |
| Casualty study of a *conventional* counterforce strike on China. | — | not found |
| SSBN crews: Type 094 ~140 each (claimed). Six boats = ~840 sailors if all were hit; on a typical day perhaps one or two at sea (~140-280 at sea). | Wikipedia (4); calculated | calculated |
| Base populations: silo-field garrisons, Longpo, Neixiang (106th Brigade, ~20 H-6N, up to 20 JL-1 ALBMs). | Kristensen et al. 2026 (2) for units; head counts not found | partly not found |
| Silo fields lie in desert/semi-desert (Gansu, Xinjiang, Inner Mongolia); kinetic attacks there would kill few civilians directly. Fallout: none from a conventional strike unless a warhead's high explosive scatters plutonium (no nuclear yield). | Calculated reasoning; plutonium dispersal from a struck warhead is a real risk documented in accident histories (memory: Palomares 1966, Thule 1968) | reasoning |

### 5.1 Likely Chinese reaction

| Claim | Source (tier) | Status |
|---|---|---|
| Chinese strategists doubt nuclear escalation can be controlled; doctrine plans retaliatory strikes only; nuclear and conventional strategy long kept apart. | Fiona S. Cunningham and M. Taylor Fravel, "Dangerous Confidence? Chinese Views on Nuclear Escalation," *International Security* 44:2 (Fall 2019), pp. 61-109 (2) | verified (abstract) |
| Chinese writers have discussed adjusting no-first-use if conventional attacks threaten nuclear forces (Science of Military Strategy debates). | Memory (Cunningham & Fravel 2015; Kulacki translations, UCS 2014). Check. | memory |
| China moving to launch-on-warning means a detected strike in progress invites launch of surviving forces. | DoD CMPR (1) | claimed |

### 5.2 Likely Russian reaction

| Claim | Source (tier) | Status |
|---|---|---|
| Russian nuclear "Basic Principles," signed by Putin 18 Nov 2024: nuclear use permitted on "reliable data on a massive launch (takeoff) of air and space attack weapons" (aircraft, cruise missiles, drones, hypersonic vehicles) crossing Russia's border; aggression by a non-nuclear state with nuclear-state support treated as joint attack; Belarus covered. | Simon Saradzhyan, Russia Matters / Belfer, 19 Nov 2024 (2) | verified |
| Russia helped build China's warning system (2019) and wants to link it to its own. | Section 3 (3) | verified / claimed |

Story use: hunter craft flying fast toward western China from the north or over Central Asia could appear on Russian
radars as a "massive launch of air and space attack weapons." Routing matters. Russia also has its own reasons to
fear it is next.

---

## Constraints the fictional craft must respect

1. **Placement accuracy: within ~5 m of each silo centre.** Snyder (2024) gives ~0.92-1.00 kill probability for a
   450 kg-class warhead at 2-3 m CEP on a 1,500 psi silo; lethal radius only ~5.6-8.9 m. Assume Chinese silos are
   1,500 psi minimum.
2. **Energy per silo: at least ~2 GJ (~450 kg TNT), better ~10 GJ (~2.4 t) for margin.** An inert impactor carrying
   2 GJ must be ~420 kg at 3 km/s, ~150 kg at 5 km/s, or ~60 kg at 8 km/s. (calculated)
3. **Minimum useful impact speed ~3 km/s for an inert impactor to beat its weight in TNT;** above ~3 km/s the
   impactor melts and makes a crater, not a deeper hole (Nelson; hydrodynamic limit ~2.8 x rod length for tungsten
   into concrete). Kinetic hits cannot reach deep tunnels or the Qinling warhead store.
4. **Aimpoints: ~370 silos (≈320 solid-fuel + ≈48 DF-5) plus ~475 ICBM launchers in total (FAS) or 550 (DoD),
   ~300 DF-26 launchers, ~20 H-6N, 6 SSBNs.** Roughly 600-850 aimpoints depending on what counts. With 8-12 craft:
   **50-100 kills per craft.**
5. **Strike window: ~4 minutes to beat the alert reaching Chinese command, ~10 minutes to beat a launch-on-warning
   decision** (DoD: detection in 90 s, alert in 3-4 min; decision time claimed only). That means **one kill every
   ~5-12 seconds per craft.**
6. **Silo spacing ~3 km inside each field** (120 silos in 1,110 km²). A craft must manoeuvre between targets in
   seconds, so it must already be in or over each field when the clock starts.
7. **SSBN sensor range: under ~1 km for magnetic detection** (MAD ~500 m slant; signal 1.65 nT at 1 km, 0.01 nT at
   5 km). Passive acoustic range unknown. **SSBNs cannot be searched for in the window: each must be trailed
   continuously before the strike** (blind search of the South China Sea ≈ 1,750 craft-hours at 1,000 km/h).
8. **Each at-sea SSBN carries 12 missiles and ~140 crew.** Missing one boat leaves up to 12 JL-class missiles that
   can reach the US (JL-3 ~10,000 km).
9. **Mobile launchers must be under persistent track before the clock starts.** A 1991 Scud crew fired and hid in
   minutes; 2,493 sorties produced no reliable kill count. DF-41/DF-31AG brigades can disperse into tunnels.
10. **Warheads mostly stored separately in peacetime ("moderate" alert)**: the craft can destroy launchers and
    missiles but not deep warhead stores; China keeps a reconstitution capability unless the stores are reached.
11. **Russian trigger: any "massive launch" of air or space attack weapons crossing Russia's border** is a
    declared nuclear-use condition (Nov 2024). Routes must avoid Russian airspace and ideally Russian radar view.
12. **Paper trail: DoDD 3000.09 needs USD(P), VCJCS and USD(A&S) sign-off before fielding, or a DepSecDef waiver
    reported to Congress (FY2026 NDAA).** Real US prompt-strike stock in Dec 2026 is at most tens of hypersonic
    rounds (8 per LRHW battery), so nothing real can substitute for the craft.

---

## Sources consulted (this session)

- Snyder 2024, *Science & Global Security*: https://scienceandglobalsecurity.org/archive/sgs32snyder.pdf
- Kristensen et al., "Chinese nuclear weapons, 2026," *Bulletin*: https://thebulletin.org/premium/2026-07/chinese-nuclear-weapons-2026/
- FAS on CMPR 2025: https://fas.org/publication/the-pentagons-slimmed-down-2025-china-military-power-report/
- Sanchez 2026, Belfer summary: https://www.belfercenter.org/research-analysis/seeing-through-transparent-oceans-emerging-technology-submarine-vulnerability-0
- Jones & Victor 2026, Brookings: https://www.brookings.edu/wp-content/uploads/2026/09/FP-20260921-ai-undersea-jones-victor.pdf
- Lieber & Press 2017, Belfer: https://www.belfercenter.org/publication/new-era-counterforce-technological-change-and-future-nuclear-deterrence
- Long & Green 2015 listing: https://www.siwps.org/publications/austin-long-stalking-the-secure-second-strike-intelligence-counterforce-and-nuclear-strategy/
- CRS IF11991 (LRHW), 7 Jul 2026: https://www.everycrsreport.com/files/2026-07-07_IF11991_9778d81c5187ff7d17b8e732515b46db4c1cccc9.html
- CRS IF11150 (DoDD 3000.09): https://www.everycrsreport.com/reports/IF11150.html
- CJCSI 3160.01 (2009, ACLU FOIA): https://assets.aclu.org/live/uploads/document/foia/drone_dod_3160_01.pdf
- Nelson, FAS PIR: https://programs.fas.org/ssp/nukes/new_nuclear_weapons/loyieldearthpenwpnrpt.html
- Kinetic bombardment (Wikipedia): https://en.wikipedia.org/wiki/Kinetic_bombardment
- GBU-57 guide: https://thedefensepost.com/2026/07/01/gbu-57-bomb-guide/ ; NPR 25 Jun 2025: https://www.npr.org/2025/06/25/nx-s1-5444307/did-america-bunker-busting-bombs-fail-reach-iran-nuclear-target
- ARRW: https://theaviationist.com/2026/10/27/usaf-agm-183a-arrw-production/
- Scud hunt: https://www.airandspaceforces.com/article/0492scud/
- Chinese missile warning system (Wikipedia): https://en.wikipedia.org/wiki/Chinese_missile_warning_system
- China's early-warning architecture (Substack, tier 4): https://ordersandobservations.substack.com/p/chinas-nuclear-early-warning-architecture
- MAD (Wikipedia): https://en.wikipedia.org/wiki/Magnetic_anomaly_detector
- Type 094 (Wikipedia): https://en.wikipedia.org/wiki/Type_094_submarine
- Underground Great Wall critique (Carnegie): https://carnegieendowment.org/research/2011/10/the-underground-great-wall-an-alternative-explanation
- FAS/NRDC 2006: https://fas.org/publication/new_report_chinese_nuclear_for/
- Cunningham & Fravel 2019: https://ssp.mit.edu/publications/2019/dangerous-confidence
- Russia doctrine 2024 (Belfer): https://www.belfercenter.org/research-analysis/new-principles-russias-nuclear-deterrence-liberalize-conditions-use

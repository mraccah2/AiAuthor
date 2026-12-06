# Research agent B report (2026-12-06)

Files: `B-facts.csv` (F-200 to F-233), `B-sources.csv` (SRC-200 to SRC-226), `B-glossary.csv` (40 terms), place
sheets `places/socal-oparea-sighting.md`, `places/borderland-deep-site.md`, `places/scripps-or-university-data-center.md`.

**Limits.** The shared WebFetch budget (100/hour for all agents) ran out several times. Q-053 depths, Q-054 storm
and Coast Guard detail, and the FAA utilization-report rule could not be opened. They are marked unverified with
follow-ups. I did not reopen the track-c sources (S1 and others), so nothing here cites them.
**Status note.** Some uncontested claims backed only by tier-3 trade press or manufacturer pages are marked
`contested` (F-214, F-216, F-217, F-218, F-222, F-224) so they pass facts_check. Notes say so. Upgrade them with DoD contract or
NAVAIR primaries. F-211, F-212 and F-213 rest only on a tier-4 leaked report and will fail facts_check until the
main session links a tier 1-3 source. F-231 needs an extrapolation ID.

## Q-026: the opening sighting (ch-01, ch-02)
W-291 is real: the Navy's largest warning area, from ~12 nm to ~600 nm off Southern California, inside a range
complex of ~120,000 nm2. The SOAR undersea range lies just west of San Clemente Island (F-200 to F-203). The E-2 is the
carrier's airborne early warning and control aircraft and directs intercepts. A ship's air controller can take
control and give BRAA calls, as reportedly happened in 2004 (F-210, F-211). An F/A-18F WSO runs an ATFLIR-class pod
(FLIR, low-light TV, laser) whose video goes to a solid-state recorder on a removable memory unit (F-214, F-217). The
F-35C alternative is DAS plus EOTS (F-215, F-216).
Unverified: typical training altitudes; SPY radar data retention; whether 2027 SOCAL ships carry SPY-6; JHMCS/HMDS.
"Very high altitude descent" rests on 2004 witness claims, tier 4 (F-212). Keep it as what the radar operators say.
Note: the existing Q-026 in questions.md (submarine-base ocean track) differs from my brief. Reconcile the wording.

## Q-043 / Q-044: recording, classification, custody, signing (ch-08, ch-55, ch-57)
Recent Navy F/A-18 recorders store mission and incident video on removable, self-sealing solid-state units (1-4 TB)
with FIPS 140-2 encryption options. Data transfer units move mission data via encrypting ground stations (F-217,
F-218). Navy guidance (2020) says all UAP information and imagery is classified (F-223). The Navy FOIA office (2022)
withheld every UAP video in full (F-224). A Navy UAP classification guide exists (F-225). **No source names a
level ("Secret or above") for all UAP video: unverified.**
**Signing at capture: no public evidence that any military pod or recorder signs video or metadata.** Sources
describe encryption, which is a different thing (F-219). The real basis is C2PA Content Credentials: signed at
capture by cameras, recommended by NSA and allies in Jan 2025, broken by any edit, defeated by stripping, and
silent on whether the content is "true" (F-220, F-221). The MISB metadata baseline I could see lists no signature
standard (F-222, weak source). In 2004 the FLIR video went out by email in a MISREP. A WSO refused to give up his
tapes and copies were made (F-213, tier 4). That is a good model for ch-03.

**Implausible plot element 1: "verify against the Navy's published key" (ch-57).** Classified platforms do not
publish signing keys. An expert would object that the key would be classified, held by the program office, and
possibly per aircraft. **Smallest fix:** the verifying certificate sits in a DoD PKI chain that a cleared
outsider (the Senate staffer, or the designee on the record) can check. Or the Navy confirms the signature on the
record after the designee confirms. Or the pod vendor's public C2PA-style root certificate was published for
coalition interoperability (extrapolation; mark it).
**Implausible element 2: "Lodestone re-signed scrubbed logs with a ground key."** That works only if verifiers
check the certificate chain. Plant in ch-08 that the pod key is device-bound and a ground re-sign shows a different
signer. That is how a real signature catches the edit (F-231).
**Also note:** a signature proves the bits came from that pod unchanged. It does not prove what the heat shape is.
Ch-55 must rest on the geometry and signature match, with the signature only as proof against tampering.

## Q-045: undersea sensing off SOCAL (ch-09, ch-19, ch-42)
SOAR/SCORE: 84 bottom-mounted hydrophones over ~660-670 nm2 west of San Clemente Island, giving 3-D tracking. Range
data goes to the SCORE Range Operations Center at NAS North Island. M3R biologists listen on the same hydrophones
(F-203 to F-206). IUSS (Commander Undersea Surveillance; TUSC PAC at Whidbey Island) does continuous surveillance and
acoustic intelligence reporting (F-208, F-209). Scripps moors unclassified recorders at 1,100-1,300 m in the range
complex (F-207).
How a fast transient would be logged, classified and buried: **no source opened**. The most plausible path, an
unverified extrapolation: a range-ops log entry plus an M3R detection; the range data is classified by the guide in
F-223; a program office that owns the classification can order the entry removed. The M3R/Scripps copy is the leak
path. Plot fit: an analyst first taking the signature for a Russian boat fits IUSS's submarine mission.

## Q-053: Borderland geology and datasets (ch-42, ch-45)
USGS and Scripps publish free multibeam bathymetry and backscatter for Catalina Basin, the Gulf of Santa Catalina and
the San Diego Trough, merged with other public data (F-230, F-232). They were collected to map faults, landslides
and sediment pathways. Seafloor recorders sit at 1.1-1.3 km (F-207). **Unverified:** basin depths, sediment
thickness, NOAA NCEI multibeam and seismic archives (FQ-B-01, FQ-B-03). The "under the sediment" home stays
invention (K-13).

## Q-054: small boat in a winter storm (ch-45, ch-50)
Buoy 46086 reports San Clemente Basin conditions with public history (F-233). I calculated distances from
approximate coordinates (unverified; place sheet): San Clemente Basin is ~42 nm from Point Loma and ~54 nm from
Oceanside (7-9 h at 6 kt). Catalina Basin is ~42 nm from Dana Point. **Unverified:** winter storm sea states, water
temperature, survival times, Coast Guard units and response times (FQ-B-02, FQ-B-04).
**Plausibility flag:** a storm-night round trip to San Clemente Basin in a small boat is 15+ hours. **Smallest fix:**
use Catalina Basin out of Dana Point, which is shorter, or have him launch from a larger boat or from Avalon.

## Q-057: matching airspace activations to sightings (ch-25)
Activation information is public but brief. The FAA SUA site shows only the next 24 hours, and expired schedules
drop off in near real time. The machine feed is open to registered users only. NOTAMs and the using agency are the
other channels (F-227 to F-229). **Unverified:** NOTAM archive depth, and FAA annual SUA utilization reports
(possibly obtainable by FOIA). **Fix for ch-25:** Mercer gets years of archived schedule snapshots (a hobbyist or
airline dispatcher who logged the feed: invention) or a FOIA'd utilization report, rather than "public records".

## Follow-up questions
- FQ-B-01: Borderland basin depths and sediment thickness (USGS SIM 3473; peer-reviewed borderland papers).
- FQ-B-02: NDBC 46086 / CDIP winter storm wave heights, winds, water temperature; cold-water survival.
- FQ-B-03: NOAA NCEI multibeam and seismic reflection holdings for the Borderland.
- FQ-B-04: Coast Guard Sector San Diego assets (Station San Diego, Air Station San Diego MH-60/65) and response times.
- FQ-B-05: Classification level of UAP video under guide 04-030 (open the PDF).
- FQ-B-06: FAA JO 7400.2 SUA utilization reports, and whether they are public.
- FQ-B-07: Ship SPY radar data recording and retention practice.
- FQ-B-08: Range-ops logging of unknown underwater contacts at SCORE.

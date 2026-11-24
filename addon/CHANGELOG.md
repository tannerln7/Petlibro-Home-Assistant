# Changelog

## 0.3.16

- Update the pinned go2rtc fork to the stable
  `v1.9.15-petlibro.1` release.
- Integrate upstream go2rtc 1.9.15 dependency updates, including
  RTP, RTCP, WebRTC, ICE, DTLS, SRTP, SCTP, and TURN libraries.
- Preserve the existing native PLAF203 transport and custom
  streaming implementation.
- Pass strict repository validation and add-on image compilation.
- Verify physical-device RTSP video and AAC audio, browser H.264
  and Opus playback, concurrent viewers, abrupt consumer
  disconnection, and stream cleanup.

## 0.3.16-beta.1

- Update the pinned go2rtc fork to `v1.9.15-petlibro.1-dev.1`.
- Integrate upstream go2rtc 1.9.15 dependency updates, including
  RTP, RTCP, WebRTC, ICE, DTLS, SRTP, SCTP, and TURN libraries.
- Preserve the existing native PLAF203 transport and custom streaming
  behavior without functional implementation changes.
- Maintained regression tests, race detection, and static Linux builds
  passed in the standalone fork. Physical-device qualification is pending.

## 0.3.15

- Promote the hardware-tested development series to stable, using the native
  PLAF203 transport in go2rtc `v1.9.14-petlibro.4`.
- Correct transport receipt independently of codec decoding, correlate native
  reset completion, preserve bootstrap receipt state, and fix fragmented AAC,
  16-bit fragment counts, and initial reliable sequencing.
- Recognize OEM feeding errors and preserve independent operational incidents
  across settings writes and reconnects. Resolve eligible failures only after
  a coherent newer successful feed, and NTP errors only after confirmed sync.
- Keep routine cloud/camera diagnostics at low verbosity, acknowledge grain
  events before downstream callbacks, and avoid duplicate failure reports.
- Run update and compatibility connection work on genuine availability changes
  rather than every return to READY after persistent settings verification.
- Improve State Agent update timeouts, polling recovery, packaging, and concise
  update lifecycle logs so expected activation downtime is not a warning.
- Release State Agent 0.4.0 with corrected pending feed-ring traversal, separate
  error-ring records, snapshot validity checks, and signed-release-owned,
  hash-verified compatibility assets without changing the update trust chain.
- Automatically reconcile required compatibility assets after usable connections
  and updates; fresh bootstrap uses the same managed manifest and file layout.
- Request compatibility activation reboot only after fresh Idle confirmation,
  outside nearby scheduled feeds, with no write/update in progress and a durable
  attempt guard. Report actual activation through **Ping mitigation active**.
- Limit routine camera info logging to stream-started and stream-ended messages,
  while retaining detailed diagnostics at debug/trace and meaningful warnings.

## 0.3.15-beta.8

- Update the embedded go2rtc fork to `v1.9.14-petlibro.4-dev.2`.
- Fix PLAF203 receive-reset bootstrap by accepting the observed device
  protocol version and correcting the initial reliable sequence.
- Add physical-device capture regression coverage for both observed
  reset-completion orderings and correlation validation.
- Confirm 1920x1080 H.264 and AAC playback in a successful five-minute
  physical-device FFmpeg decode test.

## 0.3.15-beta.7

- Update the embedded go2rtc fork to `v1.9.14-petlibro.4-dev.1` for PLAF203 physical-device qualification.
- Correct transport receipt tracking independently of H.264/AAC decoding, native
  reset correlation, bootstrap sequence continuity, and sender-clear/reset handling.
- Correct fragmented AAC and 16-bit fragment counts; align ACK scheduling with
  native protocol behavior. No additional configuration switches are required.
- Automated transport tests passed upstream; this beta requires camera hardware
  qualification before promotion to stable.

## 0.3.15-beta.6

- Automatically request a feeder reboot to activate fully deployed compatibility
  files when fresh live Idle is confirmed, no write or agent update is in
  progress, and no scheduled feeding time is nearby. Defer unknown/busy states
  and persist a per-release attempt guard to prevent repeated reboot requests.
- Keep actual mitigation activation distinct from deployment and reboot requests;
  document runtime snapshot timeout warnings and conservative activation fallback.

## 0.3.15-beta.5

- Run State Agent update and compatibility connection checks only when feeder
  availability becomes usable, not after routine settings-write verification
  or truth refreshes.
- Preserve operational errors across settings writes, reconnects, and Home
  Assistant birth; resolve NTP errors only after successful synchronization
  without clearing a feeding failure.
- Track a bounded set of session-scoped failure categories and resolve eligible
  dispensing incidents only after a coherent newer successful feed. Scheduled
  execution failures require a subsequent successful scheduled feed; unknown
  and unrelated errors remain independent.
- Preserve structured error context, deduplicate uncoded portion mismatches,
  and report command rejections as warnings rather than hardware faults.
- Do not report NTP synchronization as successful merely because a calibration
  response was sent.

## 0.3.15-beta.4

- Log expected temporary State Agent unavailability during update activation at
  debug level, while retaining a warning when bounded status polling expires.
- Add structured info logs when a State Agent update starts and when its target
  version is confirmed active; terminal failures retain warning severity.
- Reconcile signed State Agent compatibility assets automatically after
  connection and successful updates, including bounded recovery from transient
  interruptions and compatibility with the earlier fixed-operation API.
- Replace manual compatibility controls with one **Ping mitigation active**
  diagnostic and remove obsolete retained Home Assistant discovery entries.
- Make bootstrap consume the State Agent release's managed-asset manifest so
  fresh installs deploy and enable the same guarded startup and ping mitigation
  before the installer's existing final reboot.
- Limit routine camera info logging to concise stream-started and stream-ended
  lifecycle events while retaining transport and codec details at debug level.

## 0.3.15-beta.3

- Give signed State Agent uploads a separate bounded timeout so slower feeder
  flash writes do not inherit the short ordinary state-API timeout.
- Preserve update and compatibility callbacks when executor operations fail,
  allowing update-status polling to span the expected State Agent restart and
  preventing Home Assistant update state from remaining stuck on installing.

## 0.3.15-beta.2

- Include the compatibility coordinator in the generated AppDaemon runtime
  module set, preventing startup failure before older State Agent installations
  can be discovered and updated.
- Verify that every maintained AppDaemon source module is present in the
  generated runtime module set to prevent future packaging omissions.

## 0.3.15-beta.1

- Parse and classify OEM `ERROR_EVENT` messages, preserve grain error codes,
  accept OEM-specific manual-feed response codes, acknowledge grain records
  before best-effort projection, and suppress duplicate failure reports.
- Correct State Agent feed-ring traversal, expose pending `err_feed_rec.bin`
  records, and report queue/snapshot validity without writing OEM files.
- Add signed-ELF-embedded, fixed-path compatibility asset deployment with
  hash verification, atomic replacement, guarded startup backup/recovery, and
  explicit deployment/enable/active/reboot-required status.
- Add an opt-in PATH-scoped ping shim for the confirmed blocking OEM probes;
  installation and State Agent update do not enable it or reboot the feeder.
- Add an independent, opt-in signed State Agent development feed with
  exact-revision CI builds, immutable prerelease artifacts, guarded local
  signing and publication, and public post-publication verification.

## 0.3.14

- Honor the feeder's negotiated MQTT keepalive in the temporary bootstrap
  broker while retaining a separate bounded CONNECT handshake timeout.
- Move the maintained Petlibro go2rtc fork to its own directly-upstreamed
  repository, CI, and release lifecycle. Add-on builds now consume an immutable
  source release pinned by full commit and SHA-256 checksum.

## 0.3.13

- Fix the PLAF203 OTA bootstrap rejecting valid installations because a raw,
  uncompressed firmware size was compared against compressed JFFS2 free space.
- Restore the OEM firmware directly into the temporary OTA payload slot after
  handing off to a separate shell, avoiding an extra firmware-sized allocation.
- Keep the untouched OEM donor selected throughout restoration and preserve
  existing State Agent and SSH startup on failed bootstrap or recovery.
- Add regression tests for both OTA slots, copy failures, and maintenance-safe
  fallback behavior. Validated on a physical feeder through the management UI.

## 0.3.12-beta.8

- Backport the physical-device-tested PLAF203 bootstrap flash-space fix.
  Compressed JFFS2 space is no longer rejected based on raw OEM binary size.
- Restore the OEM firmware in place after a separate shell takes over from the
  temporary OTA payload, avoiding an additional full-sized firmware allocation.
- Retain the known-good OEM donor as fallback and preserve already-installed
  State Agent and SSH service startup when bootstrap recovery is needed.
- Add OTA1/OTA2 restoration and failure-path regression tests.

## 0.3.12-beta.7

- Restore PLAF203 ACK recovery by recognizing the firmware's retransmission
  channels for audio, keyframe, and inter-frame media while retaining full
  packet validation before receive-ACK accounting.
- Add capture-backed regression coverage for ACK gap closure, cumulative
  advancement, duplicate and late retransmissions, extended media layouts, and
  malformed-packet rejection. Physical-hardware validation remains pending.

## 0.3.12-beta.6

- Improve camera runtime-status reporting with session-generation tracking to prevent stale observations from being attributed to newer camera sessions.
- Improve Home Assistant device discovery consistency, including handling of Home Assistant restarts and MQTT birth notifications.
- Harden the installer with stricter firmware compatibility checks, preserved recovery snapshots, and safer bootstrap validation.
- Strengthen release integrity with immutable image tags, fail-closed artifact verification, and mandatory strict CI validation.
- Add automated live-media testing infrastructure covering WebRTC, RTSP, audio, concurrent consumers, and abrupt disconnects.
- Expand regression tests, operational documentation, and camera troubleshooting guidance.

## 0.3.12-beta.5

- Add optional inbound PLAF203 microphone audio, disabled by default
  for backward compatibility.
- Enable native AAC through the physical Petlibro stream and on-demand
  AAC-to-Opus transcoding through the bundled go2rtc/FFmpeg integration
  for WebRTC-compatible playback.
- Preserve direct H.264 delivery, shared physical camera sessions,
  independent consumer handling, and clean transcoder teardown.
- Validate microphone audio using physical hardware, native AAC and Opus
  decoding, and Chromium WebRTC audio measurements. Full speaker
  backchannel support is not yet implemented.

## 0.3.12-beta.4

- Correctly parse the capture-backed extended AAC packet forms emitted by the
  PLAF203, restoring contiguous shared audio/video receive tracking and
  preventing parser-induced ACK/NACK backlogs and video degradation when
  inbound audio is enabled.
- Serialize receiver child transfer with in-flight track forwarding during
  physical producer replacement, eliminating a concurrent receiver-graph race.
- Expand capture-backed parser tests, physical-hardware and RTSP/software AAC
  validation, and repeated race regression coverage. Inbound AAC is validated;
  speaker transmission and browser/WebRTC audio remain outside this release.

## 0.3.12-beta.3

- Fix PLAF203 SD-stream throttling when the camera retains a later AV sequence
  origin, while preserving the firmware-derived ACK/NACK window behavior and
  normal missing-packet recovery.
- Preserve decoder continuity after a reference P-picture or transport output
  drop, and maintain RTP timestamp continuity across physical producer
  replacements.
- Correct RTSP buffered-write failure handling, connection cleanup, short-write
  detection, and concurrent byte accounting; improve transport media-output
  metrics and IOCtrl response diagnostics.
- Expand hardware-informed deterministic and race regression coverage. Direct
  PLAF203 testing and software decoding informed these changes; Frigate/QSV
  compatibility has not been validated end to end. Runtime H.264 configuration
  changes and the firmware policy behind rapid-session HD/SD transitions remain
  under investigation.

## 0.3.12-beta.2

- Refactor PLAF203 camera logging around operational lifecycle,
  component diagnostics, and detailed implementation tracing.
- Improve session and producer correlation for camera startup,
  teardown, and rapid-reconnect investigations.
- Reduce routine protocol logging noise while retaining targeted
  diagnostics for hardware testing.

## 0.3.12-beta.1

- Refactor the PLAF203 live-camera path into explicit Petlibro/TUTK transport,
  physical-camera adapter, and conventional go2rtc producer responsibilities,
  while preserving the firmware-backed ACK/NACK and media-reassembly behavior.
- Normalize physical session startup and shutdown in the camera adapter,
  including typed startup retries, capture-backed HD/SD control, the standard
  AVAPI pacing command, and one best-effort `IPCAM_STOP` after a transmitted
  `IPCAM_START`.
- Make initial delivery decoder-safe by combining bounded HD SPS stabilization
  with live-GOP resynchronization, and correct video timestamp rollover and AAC
  RTP sample-clock handling.
- Remove historical camera protocol experiments from the supported
  configuration surface, publish camera runtime metadata schema version 2, and
  document retained transport recovery policy and unresolved codec-epoch
  behavior. This development release has deterministic test coverage but still
  requires physical-feeder validation.

## 0.3.11-beta.2

- Enable go2rtc API CORS responses so Home Assistant frontends on a different
  HTTPS origin can consume the feeder stream through WebRTC.

## 0.3.11-beta.1

- Replace the experimental Petlibro ACK-mode matrix with firmware-backed
  AV ACK/NACK windows, independent reliable-control acknowledgement, timing
  probe feedback, and wrap-safe receive tracking. Stop interpreting FRAMEINFO
  `onlineNum` or media family markers as HD/SD selectors.

## 0.3.10

- Normalize stock-app feeding-plan IDs into canonical Home Assistant slots 1-9
  during fresh reconciliation while preserving all other plan fields. Rewrites
  use the normal serialized MQTT acknowledgement and fresh State Agent readback
  path so existing schedules are not mutated collaterally.
- Fail closed when feeding-plan normalization cannot prove a lossless
  round-trip, including nonzero opaque tails and unsupported raw values, and
  avoid indefinite retry loops after failed normalization attempts.
- Add feeding-plan deletion by clearing a Home Assistant schedule text field.
  An exactly empty value removes only the matching plan from fresh feeder-owned
  state and writes the complete remaining collection through the same
  acknowledged and State Agent-verified transaction used for schedule creation
  and updates. Malformed JSON, whitespace, `null`, and other non-empty values
  remain invalid commands.
- Add separate stable (`main`) and development (`develop`) add-on release
  channels with fail-closed SemVer validation and immutable versioned images.
  Development builds never update `latest`; stable releases publish both the
  exact version and `latest`.

## 0.3.9

- Prevent a failed State Agent plan read from clearing feeder schedules. The
  add-on now leaves `GET_FEEDING_PLAN_EVENT` unanswered unless it has fresh,
  authoritative feeder-local truth; AF203 firmware ignores a response error
  code when a `plans` array is present and treats `plans: []` as authoritative.
- Keep the temporary bootstrap broker non-authoritative for feeding plans and
  acknowledge grain-output events with their original execution step.
- Preserve a mode-restricted, one-time copy of feeder settings and feeding-plan
  files before future bootstrap installations, without replacing that recovery
  snapshot during retries.
- Document the firmware's plan-response persistence behavior, safe bootstrap
  handoff semantics, and recovery guidance for installations made before this
  safeguard.

## 0.3.8

- Add the guided, no-UART stock-feeder installer with a single TUI workflow,
  repository-local build workspace, automatic dependency preflight, and
  generated add-on configuration.
- Build and install a pinned static ARMv7 hard-float Dropbear from official
  source, require key-only SSH recovery, and accept either generated keys,
  public-key files, or pasted OpenSSH public keys.
- Capture the feeder's factory MQTT identity through a source-restricted
  temporary broker, verify it against the final broker before OTA, restore the
  final endpoint after bootstrap, and best-effort verify a fresh OEM heartbeat
  with the configured backend broker account.
- Install the State Agent and update supervisor while preserving OEM firmware
  in both slots and selecting OTA1 for production startup. Bind protected State
  Agent tokens to the feeder/Home Assistant addresses and default generated
  update settings to the signed project release feed.
- Reject disallowed State Agent source IPs before HTTP parsing, tighten startup
  service matching and fixed helper paths, and retry transient update-status
  failures without abandoning an active update transaction.
- Harden installer secret-file creation, temporary listener restrictions,
  broker evidence validation, payload serving, and failure/recovery behavior.
- Refresh repository documentation around the production architecture,
  installation, broker-account roles, runtime state ownership, plan creation,
  retention, recovery, and development workflows.

## 0.3.6

fix: support creating new feeding plans from state-agent truth

The feeding plan write path previously assumed all PlanPatch operations
targeted an existing feeder-owned plan. This caused writes to fail when the
feeder had no stored plans or when adding a new plan ID.

Update desired-state construction to support plan creation by allowing:

- empty feeder state -> first feeding plan
- existing plans -> existing plans plus a new feeding plan

Extend PlanCollectionPredicate with explicit CREATE/UPDATE operation modes
so verification continues enforcing strict state transitions:

- UPDATE preserves existing plan IDs and feeder-owned fields
- CREATE preserves existing plans while allowing the target plan to appear

Add test coverage for new plan creation, multi-plan additions, and invalid
creation transitions while preserving existing mutation verification behavior.


## 0.3.2

- Reconstruct Home Assistant dispensing status after AppDaemon startup, feeder
  reconnect, and Home Assistant birth from a correlated live
  `ATTR_GET_SERVICE.motorState` response.
- Keep grain-output events authoritative for immediate runtime transitions and
  reject solicited responses that belong to an old connection, another
  request, or an earlier local event generation.
- Add dedicated non-retained dispensing availability and a distinct Recovering
  state while retaining durable last-dispense observations.

## 0.3.1

- Send the fresh feeder-owned `audio_url` together with `enableAudio` when
  enabling Meal Call, matching the firmware's grouped attribute requirement.
- Mirror the State Agent's persistent Meal Call audio URL into Home Assistant
  while continuing to reject unsafe URL edits.

## 0.3.0

- Add the maintained feeder-resident State Agent source and replace the
  observational decoder with the audited 236-byte `state.bin`, 47-byte plan,
  and 51-slot feed-event queue layouts.
- Classify feeder fields as persistent, effective-cached, or runtime and verify
  writable controls only against persistent switch/configuration fields.
- Correct sound verification to `sound_switch` at offset `0x21`, decode
  unaligned multi-byte camera/detection fields at full width, and expose raw
  minute durations without enum assumptions.
- Preserve stable feeding-plan protocol/opaque fields while excluding runtime
  execution state and regenerated target sync metadata from schedule equality.
- Describe `/v1/feed-events` as a pending store-and-forward queue rather than
  durable feeding history.

## 0.2.9

- Acknowledge sparse `ATTR_PUSH_EVENT` messages before processing optional
  telemetry, tolerate missing and unknown fields, and isolate telemetry callback
  failures so they cannot break the feeder protocol exchange.
- Treat persistent fields in attribute pushes only as state-agent refresh hints;
  feeder-local `/v1/core` truth remains authoritative.
- Contain MQTT parser and handler failures with sanitized context so sensitive
  fields such as `cameraAuthInfo` cannot leak through AppDaemon exception
  formatting.
- Add opt-in raw state-agent reads and raw-settings comparison support for
  capture-backed investigation of unresolved persisted-field mappings.

## 0.2.8

- Make the authenticated feeder-side state API authoritative for persistent
  settings and feeding plans; retained Home Assistant and AppDaemon storage
  values are now mirror/diagnostic state only.
- Add explicit reconciliation, revision polling, serialized pending writes,
  MQTT acknowledgement correlation, feeder-local verification, and divergence
  handling. Persistent writes are blocked while the state API is unavailable.
- Build every feeding-plan edit and feeder plan-response from a fresh
  `/v1/core` read, preserve opaque per-plan fields, send the complete
  collection, and verify that no plan was added, removed, or changed
  collaterally.
- Add state-agent URL, bearer-token, and timeout options plus focused parser,
  coordinator, retained-command, configuration, and feed-plan regression tests.
- Split the AppDaemon controller into focused transport, protocol, backend,
  command, mapping, plan, HA projection, telemetry, and storage modules. Remove
  the old parallel setting/plan projection paths and centralize persistent
  command mappings around the coordinator authority model.

## 0.2.7

- Persist and republish accepted feeding-plan edits so all nine Home Assistant
  text entities retain their updated values after a page refresh.
- Bind every feeding-plan command topic to its corresponding slot and reject a
  JSON `id` that does not match the edited slot.
- Add concise success and mismatch diagnostics without logging feeding-plan
  contents.
- Replace opaque Home Assistant entity names and enum choices with readable
  labels while preserving entity IDs, MQTT topics, and raw protocol values.

## 0.2.6

- Apply sparse `ATTR_PUSH_EVENT` updates only to the settings groups actually
  present, preventing feeder-reported camera-resolution changes from
  republishing or clearing unrelated food, audio, recording, and detection
  state.
- Preserve absent food-state booleans and improve invalid feeding-plan JSON
  diagnostics without logging the submitted schedule.
- Clarify that the feeder-reported camera resolution is separate from the
  active go2rtc stream resolution.
- Add a writable Home Assistant bowl-configuration select backed by the
  feeder's `bowlMode` attribute, while keeping scheduled and manual-feed
  portion quantities unchanged.

## 0.2.5

- Stop copying the add-on-only `mqtt_host` into the physical feeder during
  startup. Endpoint persistence is now disabled by default and requires a
  separate feeder-facing host, an explicit opt-in, and DNS/address/TCP
  validation before `DEVICE_CONFIG_SYNC` can be sent.
- Add startup, validation, send-attempt, and acknowledgement logging for safe
  feeder broker migration and recovery.
- Fix AppDaemon executor completion handling so successful address resolution
  updates the private registry, renders the go2rtc stream, and reloads go2rtc.
  Failed, malformed, exceptional, and stale completions now release their
  attempt guard so later retries are not suppressed.
- Propagate an already-discovered camera UID into dynamically rendered feeder
  controllers and add a one-time, actionable power-cycle message when startup
  identity traffic was missed.
- Make heartbeat restart transitions idempotent, avoid first-contact storage
  warnings, and treat initial NTP drift as a deduplicated correction in progress
  until its acknowledgement fails validation or times out.
- Log an absent camera runtime status as normal startup information until a
  status file has previously existed; malformed, stale, or lost status remains
  a warning.

## 0.2.4

- Fix AppDaemon startup by rendering the user-facing `log_level` option as the
  non-reserved `petlibro_log_level` app argument, preserving Petlibro's
  lowercase and `trace` levels without overriding AppDaemon's logger.

## 0.2.3

- Pull a prebuilt amd64 add-on image from GHCR for normal Home Assistant
  installs, while retaining an explicitly documented local-development build
  path.
- Fix automatic IP resolution with a bounded cached, broadcast, candidate, and
  single-sweep strategy using the feeder's complete LAN_SEARCH3/KNOCK2 probe
  sequence.
- Run resolver subprocesses through AppDaemon's executor so MQTT callbacks stay
  responsive, with structured timeout and helper-error handling.
- Add conventional `log_level` controls, secret redaction, and trace-only raw
  MQTT and per-packet diagnostics while preserving `verbose_logs` migration.
- Report per-leg discovery sends, LAN_SEARCH_R/KNOCK_RR2 receipts, UID and nonce
  rejections, aggregate traffic, send errors, and deadline state in resolver
  JSON and debug logs.

## 0.2.2

- Fix the first-heartbeat timestamp-drift error path so a controller callback
  cannot crash before camera UID discovery and go2rtc configuration complete.
- Prevent a newly initialized empty feeding-plan collection from being pushed
  to the feeder on first contact, while preserving explicit schedule updates
  and intentional schedule clearing.

## 0.2.1

- Fix automatic feeder discovery by registering the AppDaemon MQTT callback
  with a wildcard filter, allowing concrete `dl/PLAF203/<serial>/device/...`
  topics to reach the discovery coordinator.

## 0.2.0

- Make discovery-first setup the default so users no longer need to configure
  a feeder serial, camera UID, or device IP for normal installations.
- Discover feeder serials and camera UIDs from MQTT startup traffic.
- Resolve and refresh device IP addresses with the existing LAN_SEARCH3 Go
  implementation, then persist a private device registry.
- Generate direct-IP go2rtc streams and per-device controller/status mappings
  for multiple discovered feeders.
- Publish retained discovery readiness and restart go2rtc only when its
  generated configuration changes.
- Keep legacy single-device settings and explicit per-device overrides as
  compatibility fallbacks.

## 0.1.0

- Package patched go2rtc and the PLAF203 AppDaemon controller together.
- Generate runtime configuration from Home Assistant options or Docker Compose
  environment values.
- Publish a versioned, retained MQTT camera runtime contract through AppDaemon,
  backed by atomic go2rtc lifecycle, SPS-resolution, and health status exports.
- Fix container startup by relying on the Home Assistant base image's `/init`
  entrypoint instead of passing a second `/init` argument.
- Keep the feeder and AppDaemon MQTT credential roles separate; feeder broker
  account provisioning remains external to the add-on.
- Clarify that an HD SPS transition can occur after the configured probe window.
- Add amd64 Home Assistant and Debian LXC deployment paths.
- Add privacy-safe validation, troubleshooting, and debug collection tooling.

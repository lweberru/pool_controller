# Changelog

All notable changes to this integration are documented in this file.

## [2.14.13] - 2026-12-17
- Keep the previous day's gross and net costs out of a new calendar month or year. The shared daily energy accumulator now applies the same local calendar boundaries.
- Existing recorder data stays intact. Use Pool Controller Dashboard v2.14.14 or newer for historical monthly bars based on daily readings.

## [2.14.12] - 2026-10-31
- Allow five minutes of timing reserve when assessing BlueRiiot measurement age, including the external integration source.
- Retry failed native Bluetooth reads after one minute, with at most two fast retries before returning to the configured interval.

## [2.14.11] - 2026-10-26
- Fix the manual BlueRiiot reading button being unavailable when using the BlueRiiot Bluetooth integration as the measurement source.

## [2.14.10] - 2026-10-26
- Optionally select a BlueRiiot Bluetooth integration device as the measurement source, with automatic entity mapping and delegated manual readings.
- Respect the source integration's polling interval, connectivity and measurement timestamps; reject stale measurements without a second BLE reader.
- Preserve existing direct-reader and manually configured sensor setups.

## [2.14.9] - 2026-08-13
- Rework of blueriiot integration. Optimized discovery and salt and batterie calculation
- Updated documentation


## [2.14.8] - 2026-08-09
- Release update.


## [2.14.7] - 2026-08-09
- Release update.


## [2.14.4] - 2026-08-09
- configurable water quality thresholds


## [2.14.2] - 2026-07-21
- support for critical water situations in addition to normal warnings
- support for release of alerts


## [2.14.1] - 2026-07-21
- fine tuning of dynamic target temp
- optimize of ha api tool


## [2.14.0] - 2026-07-21
- refactoring and remove of unused sensors
- bugfix for config flow


## [2.13.5] - 2026-07-21
- refactor of config flow and remove of bugs cause of blueriiot feature


## [2.13.4] - 2026-07-21
- service to get config settings


## [2.13.3] - 2026-07-20
- fix for missing data points


## [2.13.2] - 2026-07-20
- Fix for blueriiot config flow


## [2.13.1] - 2026-07-20
- Sync scan logic with real scans by sensor


## [2.13.0] - 2026-07-19
- Notify mobile device on water quality issues or sensor health topics


## [2.12.0] - 2026-07-19
- Direct Integration for blueriiot connect via esp32 bluetooth proxy


## [2.11.1] - 2026-07-16
- Fix for config flow


## [2.11.0] - 2026-07-16
- Sensor Reachability Feature


## [2.8.3] - 2026-06-29
- Fix for effective targeting defaults and docu


## [2.8.2] - 2026-06-25
- Fix for auto enable of aux_allowed


## [2.8.1] - 2026-06-19
- Release update.


## [2.8.1] - 2026-06-19
- Rate Limit one time ignore when activating dynamic target temp


## [2.8.0] - 2026-06-16
- Stabilisiert Chemie-Empfehlungen mit historienbasierter Median-Logik statt Einzelmessungen
- Blockiert Alkalinitäts-Aktionen während/kurz nach Baden, Chloren, Boost, Pause und bei Messsprung-Cooldown
- Persistiert Chemie-Historie und Cooldown über Home-Assistant-Neustarts via entry options
- Erweitert Config- und Options-Flow um einfache Chemistry-Tuning-Parameter (TDS, Alkalinität, Cooldown, Lookback, Min-Samples)
- Aktualisiert Entitäten/Service-Dokumentation und ergänzt klare Hinweise: Schätzung ist kein Laborwert
- Ergänzt/überarbeitet Übersetzungen (de/en/es/fr) für neue Chemistry-Flow-Felder


## [2.7.2] - 2026-06-12
- IDLE State Support


## [2.7.1] - 2026-06-10
- service calls to modify settings
- new default values for target temp settings


## [2.7.0] - 2026-06-10
- Dynamic Target Temperature via Season and Weather


## [2.6.0] - 2026-06-07
- Stabilisiert Chemie-Empfehlungen mit historienbasierter Median-Logik statt Einzelmessungen
- Blockiert Alkalinitäts-Aktionen während/kurz nach Baden, Chloren, Boost, Pause und bei Messsprung-Cooldown
- Persistiert Chemie-Historie und Cooldown über Home-Assistant-Neustarts via entry options
- Erweitert Config- und Options-Flow um einfache Chemistry-Tuning-Parameter (TDS, Alkalinität, Cooldown, Lookback, Min-Samples)
- Aktualisiert Entitäten/Service-Dokumentation und ergänzt klare Hinweise: Schätzung ist kein Laborwert
- Ergänzt/überarbeitet Übersetzungen (de/en/es/fr) für neue Chemistry-Flow-Felder


## [2.5.2] - 2026-06-06
- fix for debouncing off -> on and on -> off


## [2.5.1] - 2026-06-06
- Boost did not activate switches fixed


## [2.5.0] - 2026-06-06
- Bug deaktivating Maintanance fixed
- Boost Mode added to allow heating without interruption after a total water exchange.


## [2.4.3] - 2026-06-01
- pause still did not work.


## [2.4.2] - 2026-06-01
- Pause action working fix


## [2.4.1] - 2026-05-31
- Fix for calculation of heat_loss_w_per_c during summer. Not not a single messurement is used but a learning curve.
- Prevent preheat to start the pool during quite hours


## [2.3.43] - 2026-03-19
- Release update.


## [2.3.42] - 2026-03-18
- Release update.


## [2.3.41] - 2026-03-17
- Release update.


## [2.3.40] - 2026-03-05
- Wrong Power Mapping and new Power Sensor as a sum of all power sources. Fix for pv card.


## [2.3.39] - 2026-03-05
- Release update.


## [2.3.39] - 2026-03-05
- Cost Fix for Netto costs with pv usage.


## [2.3.38] - 2026-03-04
- Add configurable power-saving stage minimum runtime (`power_saving_min_run_minutes`) in PV setup/options to reduce stage flapping during short PV drops.
- Use smoothed PV surplus (`pv_smoothed`) instead of raw surplus for power-saving stage threshold decisions, with safe fallback to raw value while smoothing initializes.

## [2.3.37] - 2026-03-03
- Fix power-saving stage-1 runtime behavior: pump/main run now requires active heating demand and no longer continues indefinitely after target temperature is reached.
- Keep stage-2/aux safety behavior unchanged; auxiliary heating remains demand-gated and turns off at/above target temperature.

## [2.3.36] - 2026-03-02
- Fix power-saving stage-2 reachability: when `power_saving_aux_allows` is true, heating is now allowed to enter the aux-heating demand path.
- Resolve logic gap where stage-2 thresholds could be met but `should_aux_on` stayed false because `heat_allowed` never opened in pure power-saving operation.
- Keep existing safety gates (maintenance/pause/quiet/away/target temperature) intact.

## [2.3.35] - 2026-03-02
- Fix consistency of `power_saving_preheat_use_aux_estimate`: in power-saving mode the toggle now controls both preheat estimation and actual auxiliary-heater usage during preheat.
- Behavior with toggle `on`: preheat actively uses auxiliary heating and estimation includes aux power.
- Behavior with toggle `off`: auxiliary heating remains PV-stage-gated and preheat estimation stays conservative (base power only).
- Update translations (de/en/es/fr) and docs to reflect the execution + estimation coupling.

## [2.3.34] - 2026-03-02
- Replace fixed power-saving reserve behavior with configurable threshold scaling via `power_saving_threshold_factor_percent` (50–150%, default 105%).
- Add a new PV/options toggle `power_saving_preheat_use_aux_estimate` (default: enabled) so users can choose whether preheat estimation in power-saving mode includes auxiliary heater power.
- Keep calendar preheat/event behavior intact while making preheat timing strategy user-configurable for better trade-off between cost and target-temperature reliability.
- Update translations (de/en/es/fr) and docs for the new power-saving settings.

## [2.3.33] - 2026-03-02
- Rework daily net-cost calculation to be accumulator-based only: `net_daily = gross_daily_accum - pv_credit_accum + feed_in_loss_accum` with safety clamps.
- Remove direct daily net recalculation from `daily_kwh * current_price` to avoid artificial behavior during tariff/sensor dynamics.
- Keep daily net monotonic (non-decreasing) without forcing jumps to gross; preserve `net <= gross` invariant.
- When `solar_energy_entity_daily` is configured, integrate PV credit and feed-in-loss via daily solar deltas; keep instantaneous-overlap integration as fallback only when no daily solar sensor is present.

## [2.3.32] - 2026-03-01
- Add PV/power-saving diagnostics for frontend charting: expose `pv_house_load`, `pv_surplus_for_pool`, `power_saving_pump_threshold`, and `power_saving_aux_threshold` as coordinator data and sensors.
- Add translations (de/en/es/fr) for the new PV/power-saving diagnostic sensors.

## [2.3.31] - 2026-03-01
- Improve climate HVAC display during power-saving pump-heating stage: show `HEAT` for stage-1 heating contribution (with compatibility fallback on run reason).
- Expand power-saving documentation with explicit trade-offs: potentially longer runtime/noise windows and installation-dependent heat-up efficiency differences versus stronger auxiliary-heater usage.
- Add practical estimation guidance (formulas and comparison workflow) to quantify expected net-cost savings and runtime increase before choosing a default operating mode.

## [2.3.30] - 2026-02-28
- Improve power-saving runtime stability: short live-sensor dropouts no longer cause immediate OFF/ON flapping.
- Improve runtime transparency: expose explicit power-saving stage/reason state for UI diagnostics.
- Improve actuator reconciliation: desired-vs-physical switch mismatches (main/pump/aux) are actively corrected, not only on desired-state transitions.
- Refine daily net cost behavior so net accounting remains economically consistent and never exceeds daily gross cost.

## [2.3.29] - 2026-02-27
- Fix power-saving mode stability: temporary missing live sensor values no longer auto-disable the mode; it resumes automatically when values return.
- Add dedicated power-saving quick buttons (`power_saving_start`, `power_saving_stop`) analogous to away mode.
- Improve frontend status visibility for power-saving with clear PV stage signaling (off / pump stage / aux-heater stage).
- Fix daily cost logic so `energy_cost_net_daily` can never exceed `energy_cost_daily` while still accounting for feed-in opportunity cost.

## [2.3.28] - 2026-02-27
- Add new `Stromsparen` (power-saving) operation mode with climate preset integration and dedicated start/stop services.
- Add `power_saving_active` and `power_saving_available` binary sensors for dashboard/automation visibility.
- Add configurable `power_saving_filter_deadline_hour` to filter settings (setup/options), default `16`.
- In power-saving mode, defer auto-filter runs while PV is insufficient and force the run at/after the configured deadline.
- Update translations (de/en/es/fr) and documentation for the new mode and filter deadline option.

## [2.3.27] - 2026-02-26
- Release refresh for HACS distribution.
- No functional code changes; carries forward the PV sensor semantics clarification from `2.3.26`.

## [2.3.26] - 2026-02-25
- Clarify PV configuration semantics in config/options UI and docs: `pv_surplus_sensor` is treated as current PV production.
- Keep `pv_house_load_sensor` as optional input to compute available surplus internally as `production - (house_load - pool_load)`.
- Harmonize PV section labels across translations from "PV surplus" to "PV power".

## [2.3.25] - 2026-02-25
- Make pause a true hard stop: while pause is active, main/pump are forced off and no run reasons can keep them running.
- Update `stop_bathing` to also suppress calendar-driven reactivation for the currently ongoing event (pool stays off until event end unless started manually).

## [2.3.24] - 2026-02-25
- Fix options-flow behavior in the PV step: when opened via settings (gear), saving now closes the dialog instead of opening the next costs step.

## [2.3.23] - 2026-02-25
- Add optional `pv_house_load_sensor` to compute effective PV surplus internally without templates.
- Improve net-cost calculation fallback when no `solar_energy_entity_daily` is set by integrating PV overlap from power sensors.
- Keep new PV credit state persistent across restarts and update translations/docs accordingly.

## [2.3.7] - 2026-01-31
- Add pool-specific energy inputs for costs (use pool kWh instead of whole-house sensors).

## [2.3.6] - 2026-01-30
- Make daily cost sensors time-weighted and monotonic within the day (tariff applied at time of consumption).
- Derive monthly/yearly costs from daily totals to avoid tariff retroactive changes.

## [2.3.5] - 2026-01-30
- Auto-derive monthly/yearly energy totals from daily sensors when missing.
- Auto-detect AlphaESS energy sensors as defaults in the costs step.
- Clarify cost input descriptions for optional month/year fields.

## [2.3.4] - 2026-01-30
- Add daily/monthly/yearly energy inputs and cost/net cost sensors.
- Expose PV opportunity-cost (feed-in loss) period variants.
- Update translations for new costs/energy fields.

## [2.3.3] - 2026-01-29
- Fix English translation formatting and sync options/costs labels.
- Add missing costs menu/step labels in French options translations.

## [2.3.2] - 2026-01-29
- Fix options menu label for costs and add missing costs-step titles/descriptions in translations.

## [2.3.1] - 2026-01-29
- Move costs configuration to a dedicated step at the end of setup and options flow.
- Allow `input_number` helpers for electricity price and feed-in tariff entities.
- Costs are fully optional; if not configured, cost sensors remain empty.

## [2.3.0] - 2026-01-29
- Add electricity cost estimation with fixed/dynamic price and feed-in tariff.
- New diagnostic sensors: `electricity_price`, `feed_in_tariff`, `power_cost_per_hour`, `power_cost_per_hour_net`, `power_cost_feed_in_loss_per_hour`.

## [2.2.9] - 2026-01-27
- Persist filter/frost run credits across Home Assistant restarts (best-effort, throttled).

## [2.2.8] - 2026-01-26
- Adaptive heating tuning: auto-learned heat loss coefficient and startup offset.
- Updated preheat estimation to use effective heating power (loss-adjusted).
- New diagnostic sensors: `heat_loss_w_per_c` and `heat_startup_offset_minutes`.
- Heat-loss tuning uses a minimum 60‑minute window to handle sparse temperature updates.

## [1.6.30] - 2026-01-12
- Add `binary_sensor.<pool>_aux_present` — indicates whether an auxiliary heater is configured (true when `enable_aux_heating` is set or an `aux_heating_switch` is configured).
- Minor docs update to list the new binary sensor.

For previous changes see release tags on GitHub.
# Changelog

This project is released via GitHub Releases (HACS). Tags follow `vX.Y.Z`.

## Recent Updates

### v1.6.17 (Jan 2026)
- Add `sensor.*_outdoor_temp` and `sensor.*_next_frost_mins` for better frost protection observability (next duty-cycle run countdown).
- Clarify translations so `next_frost_mins` reads as “next frost protection run”, not “next frost”.

### v1.6.13 (Jan 2026)
- Expose physical switch states as binary sensors (`*_main_switch_on`, `*_pump_switch_on`, `*_aux_heating_switch_on`) for transparency in dashboards.

### v1.6.12 (Jan 2026)
- Split heating power model for preheat estimation (base + auxiliary heater contribution).

### v1.6.11 (Jan 2026)
- Fix preheat countdown by using configured heater power for estimation (no longer derived from a live power sensor).

### v1.6.10 (Jan 2026)
- Heating is now gated by explicit reasons (calendar preheat / PV surplus / bathing), plus new observability via `run_reason` / `heat_reason` sensors.

### v1.5.7 (Jan 2026)
- Updated strings.json with English as default fallback language
- Complete synchronization with translations/en.json
- Improved international usability

### v1.5.6 (Jan 2026)
- Fixed Feature Flag labels in config flow (removed verbose "Enable" prefix)
- Added comprehensive data_description for all Feature Flags
- Complete Options Flow integration for all toggles
- All changes in 4 languages (de, en, es, fr)

### v1.5.5 (Jan 2026)
- TDS maintenance monitoring with intelligent water change recommendations
- 5-tier TDS status system (optimal/good/high/critical/urgent)
- Automatic water change calculations (liters and percent)
- Binary sensor for TDS warnings

### v1.5.4 (Jan 2026)
- Salt and TDS sensors with automatic μS/cm → ppm conversion
- Saltwater pool support
- TDS conversion factor: 0.64 (standard pool water)

### v1.5.3 (Jan 2026)
- Comprehensive field descriptions for all config flow parameters
- Improved UX with data_description for 56+ fields
- Multi-language support for all descriptions

### v1.5.2 (Jan 2026)
- Added quick_chlorine_until timer sensor
- Complete timer visualization support for dashboard

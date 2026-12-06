---
name: axis-math-number-theory
description: "Modular arithmetic and exact integer math for AXIS OCR L7 Brain validation: Luhn PAN, Mod-11 Egyptian TRN, Mod-97 IBAN, ICAO 9303 MRZ, exact minor-unit currency accounting, and strict Egyptian 14-digit NID Luhn prohibition."
license: MIT
---

# AXIS Number Theory & Modular Checksums (L7 Brain)

Evolved from `mathematics-skills/number-theory` for AXIS OCR (`libs/native-brain/crate/src/checksums.rs`, `calendar.rs`, `bank_read_money.rs`, `business_rules.rs`).

## When to Activate

- Implementing, auditing, or porting L7 Brain financial and identity validators in Rust/WASM (`libs/native-brain`) or TypeScript fallbacks.
- Reconciling bank-statement running balances or financial-statement accounting equations.

## Core AXIS Rules

All validators **label** `verificationStatus` and **never silently overwrite raw optical reads**.

| Identifier | Verified function (`checksums.rs`) | Modular / structural rule | AXIS hard constraint |
| --- | --- | --- | --- |
| **Credit Card PAN** | `luhn_valid`, `is_pan_length` | Mod-10 Luhn alternating doubling ($\sum \equiv 0 \pmod{10}$) | Emit PAN as read until compliance phase; never log full PAN. |
| **Egyptian TRN (`EGY_CORP_V26`)** | `trn_mod11_valid` | Modulo-11 weighted digit check | Normalize Arabic-Indic digits before checking; label mismatches only. |
| **IBAN** | `iban_valid` | ISO 7064 Mod-97-10 ($\text{rearranged numeric} \equiv 1 \pmod{97}$) | Compute incrementally in digit chunks to prevent 64-bit integer overflow `[proved]`. |
| **Passport MRZ** | `mrz_checksum_valid` | ICAO 9303 repeating weights $(7, 3, 1) \pmod{10}$ | Preserve exact Line-2 check-digit indices. |
| **Egyptian 14-digit NID (`EGY_NID_V26`)** | Structural checks (`calendar.rs`, NID parser) | `^[23][0-9]{13}$`, century `2`/`3`, valid `YYMMDD`, governorate `01–35, 88`, 13th-digit gender parity | **STRICT PROHIBITION: NEVER apply Luhn Mod-10 to Egyptian 14-digit NIDs.** |

- **Exact integer minor-unit arithmetic:** Perform running-balance checks ($\text{bal}_{t-1} + \text{credit}_t - \text{debit}_t = \text{bal}_t$) in integer minor units (`i64` piasters/cents) rather than binary `f64` to eliminate floating-point rounding drift `[proved]`.
- **Parity gate:** Verify Rust vs. TS checksum equivalence via `npm run check:brain-parity` and `npm run eval:nid-cross-check`.

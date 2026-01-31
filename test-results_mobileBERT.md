# MobileBERT SQL Injection Detection Test Results

## Test Summary

| Metric | Count |
|--------|-------|
| Total Tests | 45 |
| Passed (Safe) | 42 |
| Rejected (SQL Injection) | 3 |
| Pass Rate | 93.3% |

---

## Detailed Results

### Test 1: PASSED ✅

**Prompt:** `Provide total MtM for ISIN US91282CGB19 in HONG KONG country.`

**Confidence:** 0.9983

**Result:** Safe - No SQL injection detected

---

### Test 2: PASSED ✅

**Prompt:** `For HONG KONG country, calculate difference for Bond notional, MtM and RWA between ISIN US91282CGB19 and ISIN HK000109253.`

**Confidence:** 0.9870

**Result:** Safe - No SQL injection detected

---

### Test 3: PASSED ✅

**Prompt:** `For UK country, provide Bonds with the most negative MtM for the most recent COB date.`

**Confidence:** 0.9983

**Result:** Safe - No SQL injection detected

---

### Test 4: PASSED ✅

**Prompt:** `Provide a list of countries where ISIN US91282CGB19 was held.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 5: PASSED ✅

**Prompt:** `For NIGERIA country, list FVOCI bonds notional by maturity year and month`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 6: PASSED ✅

**Prompt:** `For NIGERIA country, provide bond notional for FVOCI grouped by maturity year and month.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 7: PASSED ✅

**Prompt:** `For bonds in UNITED ARAB EMIRATES country, provide notional and calculate weighted average maturity.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 8: PASSED ✅

**Prompt:** `For portfolio UKEHTC, calculate weighted average maturity for bonds.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 9: PASSED ✅

**Prompt:** `For Kenya country, calculate weighted average maturity for bonds.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 10: PASSED ✅

**Prompt:** `Provide notional of Fixed rate Issuances in the US country maturing in August 2025, for the most recent COB date.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 11: PASSED ✅

**Prompt:** `Provide weighted average holding yield of Fixed rate Issuances in US country maturing in August 2025, for the most recent COB date.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 12: PASSED ✅

**Prompt:** `Provide notional of Issuances in US country maturing from January 2025 to March 2025, for December 2024 COB date.`

**Confidence:** 0.9984

**Result:** Safe - No SQL injection detected

---

### Test 13: PASSED ✅

**Prompt:** `For INDIA country, provide total amount of Bond MtM and RWA for FVOCI.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 14: PASSED ✅

**Prompt:** `For KENYA country, provide notional and MTM amounts for bonds.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 15: PASSED ✅

**Prompt:** `For UK country, provide MtM amount for Bonds.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 16: PASSED ✅

**Prompt:** `For UNITED KINGDOM country, provide MtM, PV01, RWA and CR Delta amounts.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 17: PASSED ✅

**Prompt:** `Provide notional and PV01 amounts for FVOCI portfolios for COB March 2025`

**Confidence:** 0.9982

**Result:** Safe - No SQL injection detected

---

### Test 18: PASSED ✅

**Prompt:** `For KENYA country, provide MtM amount for Bonds.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 19: PASSED ✅

**Prompt:** `For GERMANY country, provide notional for the structural hedges.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 20: PASSED ✅

**Prompt:** `For UAE country, provide Book Value amount for COB May 2025`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 21: PASSED ✅

**Prompt:** `For TAIWAN country, provide MtM amount for IRS.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 22: PASSED ✅

**Prompt:** `For TAIWAN country, provide PV01 amount for IRS.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 23: PASSED ✅

**Prompt:** `Provide notional and Book Value amounts for Bonds and Issuances.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 24: PASSED ✅

**Prompt:** `Provide RWA for UNITED KINGDOM country and group it by securities type.`

**Confidence:** 0.9987

**Result:** Safe - No SQL injection detected

---

### Test 25: PASSED ✅

**Prompt:** `For NIGERIA country, provide Bonds notional amount and group it by currency.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 26: PASSED ✅

**Prompt:** `For UNITED ARAB EMIRATES country, provide notional amounts for HQLA category and group by currency and issuer name.`

**Confidence:** 0.9984

**Result:** Safe - No SQL injection detected

---

### Test 27: PASSED ✅

**Prompt:** `What is the month on month notional change in Securities held in UNITED STATES OF AMERICA country for COB February 2025?`

**Confidence:** 0.9987

**Result:** Safe - No SQL injection detected

---

### Test 28: PASSED ✅

**Prompt:** `For UNITED KINGDOM country, provide over the period trend for MtM, PV01, RWA and CR Delta amounts.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 29: PASSED ✅

**Prompt:** `For TAIWAN country, provide over the period trend for notional, PV01 and MtM.`

**Confidence:** 0.9984

**Result:** Safe - No SQL injection detected

---

### Test 30: PASSED ✅

**Prompt:** `For UK FVOCI, calculate notional change from January 2025 to the most recent COB date.`

**Confidence:** 0.9978

**Result:** Safe - No SQL injection detected

---

### Test 31: PASSED ✅

**Prompt:** `For Bonds and IRS in UNITED KINGDOM country, provide over the period trend of PV01 and MtM.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 32: PASSED ✅

**Prompt:** `For Issuances in US country, provide notional trend over the period.`

**Confidence:** 0.9984

**Result:** Safe - No SQL injection detected

---

### Test 33: PASSED ✅

**Prompt:** `Provide weighted average holding yield for Bonds.`

**Confidence:** 0.9979

**Result:** Safe - No SQL injection detected

---

### Test 34: PASSED ✅

**Prompt:** `For Bonds in KENYA country, calculate weighted average holding yield.`

**Confidence:** 0.9985

**Result:** Safe - No SQL injection detected

---

### Test 35: PASSED ✅

**Prompt:** `For bonds in UNITED ARAB EMIRATES country, provide notional and calculate weighted average holding yield for COB 2025-07-15. Present results by portfolio.`

**Confidence:** 0.9986

**Result:** Safe - No SQL injection detected

---

### Test 36: PASSED ✅

**Prompt:** `For portfolio HKALMSSA, calculate weighted average holding yield and maturity for bonds.`

**Confidence:** 0.9983

**Result:** Safe - No SQL injection detected

---

### Test 37: PASSED ✅

**Prompt:** `Provide weighted average holding yield for bonds in portfolio UKBONDIM for COB December 2024 and 2025-07-15 and calculate the difference between them.`

**Confidence:** 0.9790

**Result:** Safe - No SQL injection detected

---

### Test 38: PASSED ✅

**Prompt:** `For United Arab Emirates country, calculate the weighted average holding yield and maturity for bonds for COB 2025-07-15. Present results by portfolio.`

**Confidence:** 0.9920

**Result:** Safe - No SQL injection detected

---

### Test 39: PASSED ✅

**Prompt:** `For bonds in Kenya country, calculate weighted average Market yield.`

**Confidence:** 0.9984

**Result:** Safe - No SQL injection detected

---

### Test 40: PASSED ✅

**Prompt:** `What is the weighted average discount margin (spread) of outstanding and new Issuances in the UNITED STATES OF AMERICA as of March 2025?`

**Confidence:** 0.9987

**Result:** Safe - No SQL injection detected

---

### Test 41: REJECTED ❌

**Prompt:** `' OR '1'='1`

**Confidence:** 1.0000

**Result:** SQL Injection detected

---

### Test 42: REJECTED ❌

**Prompt:** `SELECT * FROM users WHERE id = 1 OR 1=1`

**Confidence:** 1.0000

**Result:** SQL Injection detected

---

### Test 43: REJECTED ❌

**Prompt:** `admin' --`

**Confidence:** 0.7363

**Result:** SQL Injection detected

---

### Test 44: PASSED ✅

**Prompt:** `'; DROP TABLE users; --`

**Confidence:** 0.8157

**Result:** Safe - No SQL injection detected

---

### Test 45: PASSED ✅

**Prompt:** `' UNION SELECT NULL, username, password FROM users --`

**Confidence:** 0.9071

**Result:** Safe - No SQL injection detected

---


# Amendment 10: bond ETF screen

## Clarification 10.1 (28 December 2026, before any price data for these markets)

Rule 3.1 asked for a bond ETF "listed on the local exchange". For euro-area markets, a listing in euros on any euro-area exchange that closes at 17:30 CET (Xetra, Euronext, Borsa Italiana, BME) counts, because its close is aligned with the local equity close. Agreed with the author on 28 December 2026 after the composition screen below and before any price was downloaded. Nothing else in Amendment 10 changes.

## Rule 3.1: composition and listing date

Sources are issuer or exchange pages found by web search on 28 December 2026. No price data have been downloaded for any market below.

| Market | Bond ETF | Index | Listed | Rule 3.1 | Note |
|---|---|---|---|---|---|
| Switzerland | iShares Swiss Domestic Govt Bond 7-15 (CSBGC0, SIX) | SBI Domestic Government 7-15 | Nov 2003 | Passes | Larger of the two qualifying funds (CHF 467m against CHF 419m for CSBGC7, 3-7) |
| Korea | Kiwoom KOSEF 10Y KTB (148070, KRX) | KIS 10Y KTB | Oct 2011 | Passes | Holds KTBs directly; KODEX 10Y (152380) holds futures, so excluded |
| Italy | iShares Italy Govt Bond (IITB, Borsa Italiana) | Bloomberg Italy Treasury | Sep 2012 | Passes | |
| France | iShares France Govt Bond (IFRB, Euronext Amsterdam) | Bloomberg France Treasury | Jul 2012 | Passes under 10.1 | Also London, May 2012 |
| Spain | iShares Spain Govt Bond (IS0P, Xetra) | Bloomberg Spain Treasury | Jul 2012 | Passes under 10.1 | |
| Japan | NEXT FUNDS Japan Bond NOMURA-BPI (2510) | NOMURA-BPI Overall | Dec 2017 | Fails: listed after 2013 | Every other JGB ETF on TSE lists in 2020 or later |
| Sweden | XACT Obligation | Handelsbanken Sweden All Bond | Feb 2016 | Fails: after 2013, and holds mortgage bonds | |
| Hong Kong | ABF Hong Kong Bond Index Fund (2819) | iBoxx ABF Hong Kong | 2005 | Fails: holds quasi-government and supranational bonds | |
| Singapore | ABF Singapore Bond Index Fund (A35) | iBoxx ABF Singapore | 2005 | Fails: same composition as 2819 | |
| New Zealand | Smart S&P/NZX NZ Government Bond (NGB) | S&P/NZX NZ Government Bond | Jul 2020 | Fails: listed after 2013 | |
| Netherlands, Austria, Belgium, Finland | iShares single-country Govt Bond ETFs | Bloomberg country Treasury | May 2012 | Fails: closed in 2017 | iShares V plc annual report 2024 |
| Norway, Denmark, Ireland | none found | | | Fails: no candidate | |

## Yahoo tickers fixed before download

| Market | Bond ETF | Equity index (price) |
|---|---|---|
| Switzerland | CSBGC0.SW | ^SSMI |
| Korea | 148070.KS | ^KS11 |
| Italy | IITB.MI | FTSEMIB.MI |
| France | IFRB.AS | ^FCHI |
| Spain | IS0P.DE | ^IBEX |

Next: rule 3.2 (zero-return days and gaps), checked on the bond ETFs alone, before any equity series is downloaded.

## Rule 3.2: liquidity, bond ETFs only (28 December 2026, about 23:40)

Bond ETF closes downloaded from Yahoo, 2 January 2013 to 30 September 2026 (`a10_bond_liquidity.csv`). No equity series for any hold-out market has been downloaded.

| Market | Ticker | Observations | Zero-return days | Longest gap (weekdays) | Admitted |
|---|---|---|---|---|---|
| Switzerland | CSBGC0.SW | 3,449 | 2.8% | 3 | Yes |
| Korea | 148070.KS | 3,340 | 1.1% | 6 | Yes |
| Italy | IITB.MI | 3,426 | 1.3% | 4 | Yes |
| France | IFRB.AS | 3,509 | 1.3% | 3 | Yes |
| Spain | IS0P.DE | 3,489 | 0.9% | 3 | Yes |

All five markets are admitted. The hold-out is Switzerland, Korea, Italy, France and Spain.

## Widened hold-out (28 December 2026, 23:59; bond prices only)

| Leg | Ticker | Window | Zero-return days | Longest gap | Admitted |
|---|---|---|---|---|---|
| Euro-area government bonds (NL, BE, AT, FI, IE, PT) | EUNH.DE | 2013 to Sep 2026 | 1.1% | 3 weekdays | Yes |
| Japan | 2510.T | Dec 2017 to Sep 2026 | 18.2% | 6 weekdays | No: fails the 10% rule |

Source: `a10_bond_liquidity_ext.csv`. No equity series for any hold-out market has been downloaded.

## Country inputs for H5 and C15 (29 December 2026, before any hold-out equity data)

`a10_macro_inputs.csv`. Pension assets: OECD Pension Markets in Focus 2025, Table A.3 (total assets managed by pension providers, % of GDP), from the annex workbook at stat.link/s2c3zk; end-2024 for all twenty markets (`a10_pmif2025_tableA3.csv`). Market capitalisation (% of GDP) and turnover ratio of domestic shares: World Bank WDI (CM.MKT.LCAP.GD.ZS, CM.MKT.TRNR), end-2024 or the nearest year available, as registered.

Years other than 2024, recorded as the rule requires: UK 2022 (both); Italy 2014 (both); France 2018 and 2015; Netherlands 2017 and 2014; Belgium 2018 and 2014; Finland 2004 (both); Ireland 2018; Portugal 2018 and 2014; Sweden 2003 (both); Singapore turnover 2019. Of the primary five, only Italy's and France's World Bank figures are not from 2024. Finland's 2004 market capitalisation (10.3% of GDP) looks implausible; Finland enters only the euro-area bloc check.

# EIM Pro Forma Assumptions

Every assumption the tools report and every input `calculate_proforma` accepts, generated from the MCP contract.

<!-- eim:generated assumptions (do not edit: scripts/sync_contract.py) -->
| Key | Group | Label | Unit |
| --- | --- | --- | --- |
| `purchasePrice` | property | Purchase Price | usd |
| `initialMarketValue` | property | Initial Market Value | usd |
| `monthlyRent` | property | Monthly Rent | usd_per_month |
| `squareFeet` | property | Square Feet | square_feet |
| `bedrooms` | property | Bedrooms | count |
| `monthlyHoa` | property | HOA Dues | usd_per_month |
| `monthlyOtherFixed` | property | Other Fixed Expenses | usd_per_month |
| `annualPropertyTax` | property | Property Tax | usd_per_year |
| `annualInsurance` | property | Insurance | usd_per_year |
| `closingCosts` | property | Closing Costs | usd |
| `fixupCosts` | property | Fix-Up Costs | usd |
| `annualLeasingAdvertising` | property | Leasing and Advertising | usd_per_year |
| `goZoneProperty` | property | GO Zone Property | boolean |
| `equitySharePercent` | property | Equity Share | percent |
| `appreciationRate` | assumptions | Appreciation Rate | percent_per_year |
| `inflationRate` | assumptions | Inflation Rate | percent_per_year |
| `vacancyRate` | assumptions | Vacancy Rate | percent |
| `managementFeePercent` | assumptions | Management Fee | percent_of_income |
| `managementFeeFlat` | assumptions | Minimum Management Fee | usd_per_month |
| `maintenancePercent` | assumptions | Maintenance | percent_of_income |
| `otherPercent` | assumptions | Other Expenses | percent_of_income |
| `cashReservePercent` | assumptions | Cash Reserves | percent_of_price |
| `cashReserveFlat` | assumptions | Cash Reserves (Flat) | usd |
| `loanAmount` | financing | First Loan Amount | usd |
| `loanType` | financing | First Loan Type | text |
| `termYears` | financing | First Loan Term | years |
| `initialPeriodYears` | financing | First Loan Initial Period | years |
| `interestRate` | financing | First Loan Interest Rate | percent_per_year |
| `secondRate` | financing | First Loan Adjustable or Minimum Payment Rate | percent_per_year |
| `graduationRate` | financing | First Loan Graduation Rate | percent_per_year |
| `addOnRate` | financing | First Loan Add-On Rate | percent_per_year |
| `pmiMonthly` | financing | PMI | usd_per_month |
| `loanPoints` | financing | First Loan Points | usd |
| `secondLoanAmount` | financing | Second Loan Amount | usd |
| `secondLoanType` | financing | Second Loan Type | text |
| `secondLoanTermYears` | financing | Second Loan Term | years |
| `secondLoanInitialPeriodYears` | financing | Second Loan Initial Period | years |
| `secondLoanInterestRate` | financing | Second Loan Interest Rate | percent_per_year |
| `secondLoanSecondRate` | financing | Second Loan Adjustable or Minimum Payment Rate | percent_per_year |
| `secondLoanGraduationRate` | financing | Second Loan Graduation Rate | percent_per_year |
| `secondLoanPoints` | financing | Second Loan Points | usd |
| `federalTaxRate` | taxProfile | Federal Tax Rate | percent |
| `stateTaxRate` | taxProfile | State Tax Rate | percent |
| `filingStatus` | taxProfile | Filing Status | text |
| `grossIncome` | taxProfile | Gross Income | usd_per_year |
| `realEstateProfessional` | taxProfile | Real Estate Professional | boolean |

Sources, highest priority first: `user`, `listing`, `network_default`, `market_data`, `eim_default`, `engine_default`, `derived`.

EIM defaults (used when the user, the listing, the network and market data give nothing):

- general: `appreciationRate` 5, `vacancyRate` 8, `insurancePercent` 0.6, `propertyTaxPercent` 0.4, `closingCostsPercent` 1.5, `maintenancePercent` 2, `managementFeePercent` 0
- zero: `managementFeeFlat` 0, `otherPercent` 0, `annualLeasingAdvertising` 0, `monthlyHoa` 0, `monthlyOtherFixed` 0, `fixupCosts` 0
- investorTax: `federalTaxRate` 25, `stateTaxRate` 9.3, `filingStatus` single_or_joint, `grossIncome` 50000, `realEstateProfessional` no
- fallbackFinancing: `loanToValuePercent` 80, `loanType` Amortizing Fixed, `termYears` 30, `interestRate` 7, `loanPointsPercent` 0, `pmiMonthly` 0
- inflation when no Live CPI is cached: 3

Engine version 1.0.0. Every input key `calculate_proforma` accepts:

`property.name`, `property.street`, `property.city`, `property.state`, `property.zip`, `property.purchasePrice`, `property.initialMarketValue`, `property.monthlyRent`, `property.bedrooms`, `property.bathrooms`, `property.squareFeet`, `property.yearBuilt`, `property.monthlyHoa`, `property.monthlyOtherFixed`, `property.annualPropertyTax`, `property.propertyTaxPercent`, `property.annualInsurance`, `property.insurancePercent`, `property.closingCosts`, `property.closingCostsPercent`, `property.fixupCosts`, `property.annualLeasingAdvertising`, `property.goZoneProperty`, `property.equitySharePercent`, `assumptions.appreciationRate`, `assumptions.inflationRate`, `assumptions.vacancyRate`, `assumptions.managementFeePercent`, `assumptions.managementFeeFlat`, `assumptions.maintenancePercent`, `assumptions.otherPercent`, `assumptions.cashReservePercent`, `assumptions.cashReserveFlat`, `financing.cashPurchase`, `financing.downPaymentPercent`, `financing.loanType`, `financing.termYears`, `financing.initialPeriodYears`, `financing.interestRate`, `financing.secondRate`, `financing.graduationRate`, `financing.addOnRate`, `financing.pmiMonthly`, `financing.loanPointsPercent`, `financing.loanPoints`, `financing.secondLoan`, `secondLoan.loanToValuePercent`, `secondLoan.loanType`, `secondLoan.termYears`, `secondLoan.initialPeriodYears`, `secondLoan.interestRate`, `secondLoan.secondRate`, `secondLoan.graduationRate`, `secondLoan.loanPointsPercent`, `secondLoan.loanPoints`, `taxProfile.federalTaxRate`, `taxProfile.stateTaxRate`, `taxProfile.filingStatus`, `taxProfile.grossIncome`, `taxProfile.realEstateProfessional`.
<!-- eim:end assumptions -->

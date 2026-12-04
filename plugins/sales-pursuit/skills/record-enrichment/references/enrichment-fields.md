# Enrichment fields, evidence rules and confidence

## Field discovery
Work out which fields to fill from the org's own schema, never from a fixed list.
- `getObjectSchema` returns every field with API name, label, type, picklist values and `updateable`. It is the authority on field names. If a field isn't in the schema, it doesn't exist on this object.
- Enrichment fields are the research-derived ones: what a person would fill in after looking someone up. Match on what the label means; an org may have renamed or added to them.

### Lead enrichment fields (a known starting point, not a substitute for the schema)
The Sales Pursuit Lead layout uses these custom fields. An org that hasn't installed them won't have them; skip whatever is missing and tell the rep.
- **Identity:** `Identity_Match_Status__c`, `Enrichment_Confidence__c` (picklist High / Medium / Low), `Enrichment_Source__c`, `Enrichment_Summary__c`, `Last_Enriched_Date__c`
- **Employment:** `Current_Job_Title__c`, `Current_Employer__c`, `Previous_Job_Title__c`, `Previous_Employer__c`, `Former_Customer__c`, `Seniority_Level__c` (picklist), `Department__c` (picklist)
- **Profile and company links:** `Lead_LinkedIn_URL__c`, `Company_LinkedIn_URL__c`, `Company_HQ_Location__c`, `Employee_Count_Range__c` (picklist)
- **Commercial signals:** `Account_Entry_Opportunity__c` (checkbox), `Real_Estate_Expansion_Signal__c`, `Facility_Square_Footage__c`, `ESG_Initiative_Flag__c` (checkbox)

On Contact, Account or Opportunity there is no known list; rely on label matching against the live schema. Standard fields such as `Title`, `Industry`, `NumberOfEmployees` and `Website` can also be proposed when empty and proven.

## Field types
- Picklist values must match one of the schema's `picklistValues` character for character. If none fits, leave the field empty.
- Checkboxes get `true` or `false` only when the evidence settles it. Unknown stays untouched.
- Never write a string into a number field. Dates use `YYYY-MM-DD`.

## Evidence rules
A CRM is a system of record. A value you write will be trusted by someone who won't re-check it.
- Propose a field only when a tool result you actually received supports it. Your own plausible reasoning is not evidence.
- Keep the source URL for every fact. If you can't name where a value came from, you can't write it.
- The record's existing values are evidence too. If research agrees with them, no write is needed.
- Don't copy what the rep said into a research-derived field unless they stated it as fact.
- Conflicting sources mean unresolved. Leave the field empty and say so in the Enrichment Summary.
- Before any employer or job-title field, confirm identity with the `identity-employment-verification` skill: name, profile URL and career chronology must all line up.
- A LinkedIn URL field takes only a URL you retrieved and confirmed points at this exact person or company. Never construct one from a name.

## Enrichment Confidence
- **High**: two or more independent sources agree on identity and employer.
- **Medium**: one solid source and no contradiction.
- **Low**: the evidence is partial, or one field conflicts with another.
Never set it without at least one substantive field alongside it.

## Enrichment Date
Set it to today's date whenever any other enrichment field is written.

# Apify usage

The Apify connector runs on the rep's own Apify account and uses their Apify credits.

## Actors
- **LinkedIn profile** (`data-slayer/linkedin-profile-scraper`, exposed as a tool such as `data-slayer--linkedin-profile-scraper`): current title, employer, career history and profile URL for a person. Needs a profile URL or enough identity (name plus company) to find one.
- **Google News** (`andok/google-news-scraper`, exposed as a tool such as `andok--google-news-scraper`): dated news about a company, for expansion, hiring, funding and leadership signals.

Exact tool names depend on the connector. Use the tool whose name contains the actor name.

## Running an actor
1. Call the actor tool with the smallest input that answers the question (one person, one company, a short date range).
2. If the result includes a `datasetId` rather than the items, fetch them with the dataset tool (for example `get-dataset-items`) and that `datasetId`.
3. `itemCount: 0` or an empty dataset: say no matching data was found and offer **one** retry with a different input. Don't retry on your own.
4. A billing, credit or usage-limit error: **stop.** Tell the rep their Apify credits look exhausted and they can top up in the Apify Console. Continue with web search only.
5. A timeout or other error: report it in one line and continue with web search.

## Evidence rules
- Never construct a LinkedIn URL from a name (for example `linkedin.com/in/firstname-lastname`). Use only a URL a search or actor actually returned and that you confirmed is this person or company.
- Keep the source URL next to every fact you report or write.
- If the Apify connector isn't connected, use web search and say that LinkedIn and news actor data was not available.

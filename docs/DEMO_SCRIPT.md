# Three-minute demo

1. Open the app. The name, logo, and home page are unchanged. Upload is the same flow. The browser stores an owner token and sends `X-Owner-Token`.
2. Upload two text PDFs, or use reports you already indexed on this branch. Open **Research**, select the documents, and ask "What was revenue growth?".
3. Point at the agent list: retrieval runs, then financial and risk are skipped or parallel based on the question. The quality panel shows the score, n/a metrics, hard failures, and each attempt.
4. Ask for a dividend figure that is not in the file. The status should be `abstained` rather than a guessed number.
5. Open **Benchmark**. Read the banner: these percentages are from 40 synthetic snippets, `live_api` is `not_executed`, and token cost is zero. Compare baseline citation precision and abstention with the verified pipeline.
6. If asked about security: chat without an owner filter used to be able to search the whole Pinecone index. It now filters on `owner_id`, and a document id alone is not access.

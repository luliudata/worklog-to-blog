# Redaction checklist

Use this list before you publish anything the skill produced. The redaction report should already flag most of these, but a human eye is the last line of defence.

## People

- [ ] Real names of colleagues, managers, reports
- [ ] Real names of clients / customers
- [ ] Real names of interviewees or candidates
- [ ] Distinctive quotes that identify a specific person
- [ ] Team sizes small enough to identify individuals ("the two people on the platform team")

## Companies & clients

- [ ] Your employer's name
- [ ] Parent company, subsidiary, brand names
- [ ] Client / customer company names
- [ ] Vendor names where the relationship is confidential
- [ ] Sector / geography combinations narrow enough to identify ("the only UK challenger bank that…")

## Internal projects & systems

- [ ] Internal codenames
- [ ] Internal product names
- [ ] Internal repo names
- [ ] Ticket IDs (JIRA/Linear/GitHub org-slug)
- [ ] Slack channel names
- [ ] Wiki / Confluence page titles

## URLs & endpoints

- [ ] Private git URLs (`git@github.com:org/...`)
- [ ] Internal domains (`*.internal`, `*.corp`, VPN-only hosts)
- [ ] Private S3 bucket names, GCS bucket names
- [ ] Signed URLs
- [ ] Any URL you would not put in a public tweet

## Cloud identifiers & credentials

- [ ] AWS account IDs (12-digit numbers)
- [ ] GCP project IDs
- [ ] Azure subscription IDs
- [ ] Full ARNs / resource IDs
- [ ] IAM role names that reveal internal structure
- [ ] API keys, tokens, secrets, JWTs
- [ ] `.env` values pasted into logs
- [ ] Database connection strings

## Logs & code

- [ ] Real stack traces with internal package paths
- [ ] Real hostnames in logs
- [ ] Real user IDs
- [ ] Real code from private repos (rewrite as a fictional simplified version)
- [ ] SQL queries against real tables

## Architecture

- [ ] Diagrams of internal systems
- [ ] Names of internal services that reveal the design
- [ ] Vendor + configuration combinations that reveal proprietary choices
- [ ] Cost figures for internal infrastructure

## Metrics

- [ ] Exact revenue / ARR / margin figures
- [ ] Exact user counts / DAU / MAU
- [ ] Exact model performance on internal data
- [ ] Exact latency / throughput SLAs
- [ ] Headcount, hiring plans

## Incidents & unreleased work

- [ ] Post-mortems of undisclosed incidents
- [ ] Details of security incidents
- [ ] Features on the roadmap but not launched
- [ ] Deals / partnerships not announced
- [ ] Layoffs / re-orgs not public

## Personal data

- [ ] Customer names, emails, addresses, IDs
- [ ] Employee HR data
- [ ] Salary information
- [ ] Any data that would violate GDPR / your privacy policy

## Screenshots (v0: manual)

The skill does not OCR screenshots yet. Before including any screenshot:

- [ ] Redact any text visible in the image (blur, black-box)
- [ ] Check the browser tab titles
- [ ] Check the sidebar (channel names, project names)
- [ ] Check timestamps that might correlate with a real incident
- [ ] Consider recreating the screenshot with fake data instead

---

**When in doubt: cut it, or generalise it.** Once it's public, it's public.

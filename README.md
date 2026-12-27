![BuiltWith & Wappalyzer Alternative + Bulk MX Email Enricher](https://raw.githubusercontent.com/API-Scope/API-Scope/main/banner-tech-stack.png)

<p align="center">
  <a href="https://apify.com/api_scope/contact-details-tech-stack-scraper"><img src="https://img.shields.io/badge/Try_Free_(5,000_Hits/mo)-Apify_Store-0EA5E9?style=for-the-badge" alt="Free Trial"/></a>
  <img src="https://img.shields.io/badge/Indexed_Domains-30,860+-0284C7?style=for-the-badge" alt="Domains"/>
  <img src="https://img.shields.io/badge/No_Contact-$0.00_Billed-10B981?style=for-the-badge" alt="Zero Waste"/>
  <img src="https://img.shields.io/badge/MCP-Ready-8B5CF6?style=for-the-badge" alt="MCP"/>
</p>

A **pay-as-you-go BuiltWith & Wappalyzer alternative + bulk website email extractor**. Pass up to **2,500 domains/run** to detect **55+ apps, CMS platforms & ad pixels**, follow European **`/impressum` / `/imprint` / `/about`** legal pages, and verify every email domain via **live DNS MX records**.

> **Zero-Contact-Free Billing:** Dead domains, parked sites, and websites where **no email or phone is found cost `$0.00`**. Apify's `$5` free monthly credit enriches **5,000 reachable sites free** — [open on Apify Store →](https://apify.com/api_scope/contact-details-tech-stack-scraper).

---

## 📊 2027 Benchmark: DNS MX Mail Providers (`30,860` Active Domains)

![Email Infrastructure (DNS MX) Across 30,860 Active Domains](https://raw.githubusercontent.com/API-Scope/API-Scope/main/chart-b2b-mx-2027.png)

- **Google Workspace (`37.8%`)** and **Microsoft 365 (`21.1%`)** account for nearly **60% of verified B2B email routing**, while enterprise security gateways (**Proofpoint `2.4%`, Mimecast `1.5%`, Barracuda `0.4%`**) help outbound teams segment deliverability before sending.
- Hybrid architecture serves **pre-indexed domains in `<15 ms`** while live-crawling uncached websites concurrently.

---

## 30-Second Quickstart (Python CLI)

```bash
git clone https://github.com/API-Scope/builtwith-alternative-tech-stack-email-scraper.git
cd builtwith-alternative-tech-stack-email-scraper
export APIFY_TOKEN="apify_api_YOUR_FREE_TOKEN"

# Enrich domains with 55+ tech signatures + MX-verified emails
python client.py --domains gymshark.com,allbirds.com,hubspot.com --only-active

# Force a fresh live re-crawl (bypass 14-day cache)
python client.py --domains stripe.com,linear.app --force-live
```

---

## Python Library & `cURL`

```python
from client import enrich_domains

rows = enrich_domains(
    token="apify_api_YOUR_FREE_TOKEN",
    domains=["gymshark.com", "allbirds.com"],
    fetch_contact_page=True,
    only_active=True,
)
for r in rows:
    print(r["domain"], r["primaryEmail"], r["mxProvider"], r["techStack"])
```

```bash
curl -X POST "https://api-scope--contact-details-tech-stack-scraper.apify.actor" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains":["gymshark.com","allbirds.com"],"fetch_contact_page":true}'
```

---

## 55+ Detected Technologies & Pixels
- **Ecommerce:** `shopify`, `shopify_plus`, `woocommerce`, `magento`, `bigcommerce`, `squarespace`, `wix`, `webflow`
- **Email / SMS / CRM:** `klaviyo`, `attentive`, `postscript`, `omnisend`, `mailchimp`, `hubspot`, `salesforce`, `privy`
- **Ad Pixels & Analytics:** `meta_pixel`, `tiktok_pixel`, `pinterest_tag`, `snap_pixel`, `linkedin_insight`, `google_ads_tag`, `ga4`, `gtm`, `hotjar`, `clarity`, `segment`, `mixpanel`, `amplitude`
- **Support / Reviews / Payments:** `gorgias`, `intercom`, `zendesk`, `crisp`, `tidio`, `judgeme`, `yotpo`, `loox`, `okendo`, `recharge`, `stripe`, `paypal`, `klarna`, `afterpay`, `shop_pay`

---

## MCP Setup (Claude / Cursor)

```json
{
  "mcpServers": {
    "tech-stack-emails": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "api_scope/contact-details-tech-stack-scraper"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

Explore the full **[API Scope Intelligence Suite →](https://github.com/API-Scope)** · **[DEV.to Articles →](https://dev.to/api-scope)**

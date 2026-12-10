---
layout: default
---

# Kai Marinko

<p class="lede">I'm a customer success manager at a B2B healthtech SaaS. I wrote the foundations for how our customer experience team uses AI, and I build the systems my team runs on, measuring what each one changes.</p>

<div class="results">
  <div><strong>15x</strong><span class="what">faster churn call prep</span> <span class="label estimate">Estimate</span></div>
  <div><strong>6 of 6</strong><span class="what">people on my team use my tools</span></div>
  <div><strong>8.8 to 19.2 hrs</strong><span class="what">of inbox time back each month</span> <span class="label estimate">Estimate</span></div>
  <div><strong>Hours to 5 min</strong><span class="what">for customer data questions</span> <span class="label estimate">Estimate</span></div>
</div>

{% assign studies = site.pages | where: "layout", "case-study" | sort: "order" %}
{% assign themes = "gtm-engineering,revenue-ops,ai-systems,data,strategy" | split: "," %}
{% for theme in themes %}
{% assign group = studies | where: "theme", theme %}
{% if group.size > 0 %}
## {{ site.data.themes[theme] }}
<div class="cards">
{% for s in group %}
  <a class="card" href="{{ s.url | relative_url }}"><h3>{{ s.title }}</h3><p>{{ s.summary }}</p>{% if s.adopted == true %}<p><span class="badge">Team adopted</span></p>{% endif %}</a>
{% endfor %}
</div>
{% endif %}
{% endfor %}

## Also built

- A sync that keeps a key account's site tracker in line with live billing data: 60 minutes by hand down to 2, 30x faster <span class="label estimate">Estimate</span>
- An outreach call list covering 617 sites across 46 groups, with each site's product status driven by formulas so it stays current <span class="label measured">Measured</span>

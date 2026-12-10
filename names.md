---
title: Names
description: "Every CMU Web project's name, tagline and home page heading, including the names reserved for projects to come."
nav_order: 7
nav_secondary: true
---

# Names

Every CMU Web project, built or to come, with its tagline and its home page
heading. Themes are named "A & B": an idiom with a Carnegie Mellon noun
swapped in, or a Carnegie Mellon noun paired with what the platform does.
Their home pages are headed "CMU Style for" the platform. Tools are
portmanteaus or compounds, and their home page headings play on their
names. Each tagline appears on its project's own site; a theme doesn't give
one to the sites that use it.
{: .text-intro}

{%- comment -%} Each kind's table, from _data/names.yml {%- endcomment %}
{% for group in site.data.names %}
## {{ group.kind }}

<table>
  <thead>
    <tr><th>Name</th><th>For</th><th>Tagline</th><th>Home Page Heading</th><th>Status</th></tr>
  </thead>
  <tbody>
    {%- for row in group.rows %}
    {%- assign home = site.pages | where: "repo", row.repo | first %}
    {%- assign project = site.data.projects | where: "repo", row.repo | first %}
    <tr>
      <td>{% if row.repo and home %}<a href="{{ home.url | relative_url }}">{{ row.name }}</a>{% elsif row.status == "Released" and project.url and project.url != "" %}<a class="external" href="{{ project.url }}">{{ row.name }}</a>{% else %}{{ row.name }}{% endif %}</td>
      <td>{{ row.for }}</td>
      <td>{{ row.tagline | default: "Not set" }}</td>
      <td>{{ row.heading | default: "Not set" }}</td>
      <td>{{ row.status }}</td>
    </tr>
    {%- endfor %}
  </tbody>
</table>
{% endfor %}

---
permalink: /
layout: home
---

## About Me

I am a second-year Ph.D. student in Computer Engineering at the University of Virginia, where I work in the [High-Performance Low-Power Lab (HPLP)](https://engineering.virginia.edu/labs-groups/high-performance-low-power-lab) with Prof. Mircea R. Stan. Before that, I received my B.Eng. from ShanghaiTech University, where I was advised by Prof. Xin Lou.

My research focuses on **hardware design and verification for edge computing**, where devices must be secure enough to hold personal data and efficient enough to run on a battery.

On the security side, I develop scalable formal methods that prove a hardware design does not leak secrets, combining IC3/PDR-based model checking with LLM-guided, solver-validated decomposition, and I study GNN-based hardware Trojan detection.

On the efficiency side, I work on LLM accelerators that scale their precision and keep learning during inference, and on adiabatic computing in advanced FinFET nodes, where I lead a 12&nbsp;nm FinFET test chip now in tape-out. I also explore oscillator-based Ising machines.

## News

<ul class="rows">
{% for n in site.data.news %}<li><time>{{ n.date }}</time><div>{{ n.text | markdownify }}</div></li>
{% endfor %}</ul>

## Publications

<ul class="rows papers">
{% for p in site.data.papers %}<li><time>{{ p.year }}</time><div><div class="title"><a href="{{ p.url }}">{{ p.title }}</a></div><div class="meta">{{ p.authors | markdownify | remove: "<p>" | remove: "</p>" | strip }}</div><div class="meta"><em>{{ p.venue }}</em>{% if p.award %} · <b class="hl">{{ p.award }}</b>{% endif %}{% if p.note %} · <span>{{ p.note }}</span>{% endif %}</div><div class="links">{% for l in p.links %}<a href="{{ l.url }}">{{ l.name }}</a>{% endfor %}</div></div></li>
{% endfor %}</ul>

<p class="all"><a href="{{ site.author.googlescholar }}">All publications on Google Scholar</a></p>

## Education

<ul class="rows">
<li><time>2025–</time><div><strong>University of Virginia</strong><br>Ph.D. in Computer Engineering. Advisor: Prof. Mircea R. Stan</div></li>
<li><time>2020–24</time><div><strong>ShanghaiTech University</strong><br>B.Eng. in Electronic Information Engineering. Advisor: Prof. Xin Lou</div></li>
</ul>

## Honors

<ul class="rows">
<li><time>2026</time><div><b class="hl">Best Paper Award</b>, IEEE International Conference on Computer Design (ICCD)</div></li>
<li><time>2026</time><div>DAC Young Fellow, ACM/IEEE Design Automation Conference</div></li>
<li><time>2025</time><div>Provost Fellowship, University of Virginia</div></li>
<li><time>2025</time><div>Student Travel Grant, IEEE ISCAS</div></li>
<li><time>2024</time><div>Outstanding Graduate of Shanghai City</div></li>
<li><time>2024</time><div>Outstanding Graduate of ShanghaiTech University</div></li>
</ul>

## Service

Reviewer for *IEEE Transactions on Computers* (TC), *IEEE Transactions on Very Large Scale Integration (VLSI) Systems*, IEEE ISCAS 2025–2026, IEEE ICECS 2026, and IEEE APCCAS 2026.
